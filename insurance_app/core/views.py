from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages

from .forms import CSVUploadForm, SearchForm, ChatForm
from .mongo import get_patients
from .agents import InsuranceReportAgent, InsuranceChatbotAgent

import csv
import io
from reportlab.pdfgen import canvas


# Home Page
def home(request):
    return render(request, "core/home.html")


# CSV Upload (optional)
def upload_csv(request):
    collection = get_patients()
    inserted_count = 0

    if request.method == "POST":
        form = CSVUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = form.cleaned_data["file"]
            try:
                data = uploaded_file.read().decode("utf-8")
                csv_file = io.StringIO(data)
                reader = csv.DictReader(csv_file)

                docs = [row for row in reader]
                if docs:
                    collection.insert_many(docs)
                    inserted_count = len(docs)
                    messages.success(request, f"Uploaded {inserted_count} records")
                else:
                    messages.warning(request, "CSV looks empty.")
            except Exception as e:
                messages.error(request, f"CSV error: {e}")
    else:
        form = CSVUploadForm()

    return render(request, "core/upload_csv.html", {"form": form})


# Patient Search Page
def search_patient(request):
    agent = InsuranceReportAgent()
    results = []
    query_name = None

    if request.method == "GET" and "name" in request.GET:
        form = SearchForm(request.GET)
        if form.is_valid():
            query_name = form.cleaned_data["name"].strip()
            if query_name:
                results = agent.search_by_name(query_name)
    else:
        form = SearchForm()

    return render(
        request,
        "core/search.html",
        {"form": form, "results": results, "query_name": query_name},
    )


# Chatbot Page
def chatbot(request):
    agent = InsuranceChatbotAgent()
    answer = None

    if request.method == "POST":
        form = ChatForm(request.POST)
        if form.is_valid():
            question = form.cleaned_data["question"]
            answer = agent.answer(question)
    else:
        form = ChatForm()

    return render(request, "core/chatbot.html", {"form": form, "answer": answer})


# PDF Export Feature
def download_pdf(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()

        if not name:
            return HttpResponse("No patient name provided")

        agent = InsuranceReportAgent()
        results = agent.search_by_name(name)

        if not results:
            return HttpResponse("No records found for PDF export")

        response = HttpResponse(content_type="application/pdf")
        response["Content-Disposition"] = f"attachment; filename={name}_insurance_report.pdf"

        p = canvas.Canvas(response)
        p.setTitle(f"Insurance Report - {name}")

        x, y = 50, 800

        p.setFont("Helvetica-Bold", 16)
        p.drawString(x, y, f"Insurance Report for {name}")
        y -= 40

        p.setFont("Helvetica", 12)

        record = results[0]

        for key, value in record.items():
            p.drawString(x, y, f"{key}: {value}")
            y -= 20
            if y < 60:
                p.showPage()
                y = 800
                p.setFont("Helvetica", 12)

        p.showPage()
        p.save()

        return response

    return HttpResponse("Invalid Request")
