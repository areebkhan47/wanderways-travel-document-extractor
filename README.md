# WanderWays Travel Document Extractor

An AI-powered document extraction system developed for WanderWays Travel. The application extracts structured information from synthetic travel supplier invoices and booking forms in PDF and PNG formats.

It combines PDF text extraction, Optical Character Recognition (OCR), local AI processing, date normalization, and Pydantic validation to convert unstructured travel documents into structured JSON data.

The project also includes a synthetic dataset, labelled ground-truth records, automated tests, and an accuracy and performance evaluation system.

> **Important:** This project uses synthetic documents and fictional travel information only. No real customer or supplier documents are used.

---

## 1. Project Objectives

The main objectives of this project are:

- Generate realistic synthetic travel invoices and booking forms.
- Extract information from PDF documents and PNG images.
- Use a locally running AI model for structured information extraction.
- Convert extracted information into a consistent JSON format.
- Normalize different date formats.
- Validate extracted fields using Pydantic.
- Handle unreadable, malformed, and invalid documents safely.
- Evaluate extraction accuracy against labelled ground-truth data.
- Measure processing time and inference API costs.
- Apply basic security controls to document processing and AI input handling.

---

## 2. Key Features

### Document Processing

- Supports PDF and PNG input formats.
- Uses `pdfplumber` for PDF text extraction.
- Uses Tesseract OCR for PNG image text recognition.
- Applies image preprocessing to improve OCR readability.
- Rejects unsupported file formats.

### AI-Based Extraction

- Uses Ollama to run a local AI model.
- Uses Qwen 2.5 1.5B for information extraction.
- Requests structured JSON output.
- Uses explicit extraction instructions to reduce missing or incorrectly interpreted values.
- Avoids inventing information when fields are missing.

### Data Validation

- Uses Pydantic for schema validation.
- Checks required fields and data types.
- Validates supported currencies.
- Checks passenger counts and monetary values.
- Validates dates and travel date order.
- Rejects unexpected fields.

### Evaluation

- Compares extracted information against ground-truth labels.
- Calculates field-level accuracy.
- Calculates completely correct document accuracy.
- Measures processing time.
- Generates a JSON evaluation report.

---

## 3. Dataset Summary

The project contains 40 labelled synthetic sample documents.

| Document Category | PDF | PNG | Total |
|---|---:|---:|---:|
| Invoices | 14 | 3 | 17 |
| Booking Forms | 14 | 4 | 18 |
| Unreadable Documents | 3 | 2 | 5 |
| **Total** | **31** | **9** | **40** |

### Dataset Composition

- 35 valid synthetic documents.
- 28 PDF documents.
- 7 phone-style PNG images.
- 5 deliberately malformed or unreadable documents.
- 40 ground-truth labels.

The documents contain fictional supplier names, invoice numbers, booking references, travel dates, passenger counts, amounts, and currencies.

### Ground-Truth Data

The expected extraction values are stored in:

```text
labels/ground_truth.json
```

Each label contains the expected information for its corresponding document, along with document metadata and file status.

This ground-truth data is used by the evaluation script to measure extraction accuracy.

---

## 4. Project Architecture

The application follows a modular architecture. Each component is responsible for a specific part of the document extraction process.

### Complete Extraction Workflow

```text
             PDF / PNG Document
                     |
                     v
              Input Validation
                     |
                     v
             Document Extraction
                     |
              +------+------+
              |             |
              v             v
          PDF Text        PNG OCR
         Extraction     (Tesseract)
              |             |
              +------+------+
                     |
                     v
               Extracted Text
                     |
                     v
             AI Information
                Extraction
                     |
                     v
              JSON Response
                     |
                     v
              Date Normalization
                     |
                     v
              Pydantic Validation
                     |
              +------+------+
              |             |
              v             v
          Valid Data     Validation
                           Errors
              |             |
              +------+------+
                     |
                     v
               JSON Output
```

### Project Folder Structure

```text
wanderways-travel-document-extractor/
|
|-- generator/
|   |-- __init__.py
|   |-- data_generator.py
|   |-- document_generator.py
|   |-- generate_dataset.py
|
|-- dataset/
|   |-- pdf/
|   |   |-- invoices/
|   |   |-- booking_forms/
|   |
|   |-- png/
|   |   |-- invoices/
|   |   |-- booking_forms/
|   |
|   |-- malformed/
|
|-- labels/
|   |-- ground_truth.json
|
|-- extractor/
|   |-- schema.py
|   |-- text_extractor.py
|   |-- ai_extractor.py
|   |-- validator.py
|   |-- date_parser.py
|   |-- main.py
|   |-- evaluate.py
|
|-- tests/
|   |-- test_ai_extractor.py
|   |-- test_data_generator.py
|   |-- test_schema.py
|   |-- test_text_extractor.py
|   |-- test_validator.py
|
|-- docs/
|   |-- accuracy_report.json
|
|-- requirements.txt
|-- .gitignore
|-- README.md
```

### Important File Responsibilities

| File | Responsibility |
|---|---|
| `generator/data_generator.py` | Generates synthetic travel records and ground-truth labels. |
| `generator/document_generator.py` | Creates PDF, PNG, and malformed sample documents. |
| `generator/generate_dataset.py` | Coordinates complete dataset generation. |
| `extractor/schema.py` | Defines the Pydantic validation schema. |
| `extractor/text_extractor.py` | Extracts text from PDF and PNG documents. |
| `extractor/ai_extractor.py` | Sends document text to the local Ollama AI model. |
| `extractor/date_parser.py` | Normalizes supported date formats. |
| `extractor/validator.py` | Validates extracted information against the schema. |
| `extractor/main.py` | Provides the command-line extraction interface. |
| `extractor/evaluate.py` | Evaluates extraction accuracy and performance. |
| `labels/ground_truth.json` | Contains expected values for generated documents. |
| `docs/accuracy_report.json` | Contains the latest recorded evaluation results. |

---

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language. |
| Faker | Generates synthetic travel information. |
| ReportLab | Generates PDF documents. |
| Pillow | Image processing and preprocessing. |
| pdfplumber | Extracts text from PDF documents. |
| Tesseract OCR | Recognizes text in PNG images. |
| pytesseract | Python interface for Tesseract OCR. |
| Ollama | Runs the local AI model. |
| Qwen 2.5 1.5B | Performs AI-based information extraction. |
| Pydantic | Validates extracted information. |
| Requests | Communicates with the Ollama API. |
| pytest | Runs automated tests. |

---

## 6. Installation and Setup

### System Requirements

The following software is required:

- Python 3.11 or later.
- pip.
- Git.
- Ollama.
- Tesseract OCR for PNG image extraction.

A Windows environment is used for the development and testing instructions below.

### Step 1: Clone the Repository

Open PowerShell or a terminal:

```powershell
git clone https://github.com/areebkhan47/wanderways-travel-document-extractor.git

cd wanderways-travel-document-extractor
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv venv
```

Activate the environment:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Python Dependencies

```powershell
pip install -r requirements.txt
```

The Python dependencies include the libraries required for PDF processing, image processing, AI communication, schema validation, dataset generation, and automated testing.

### Step 4: Install Ollama

Install Ollama on your computer.

Download the required model:

```powershell
ollama pull qwen2.5:1.5b
```

The application communicates with the local Ollama API:

```text
http://localhost:11434/api/generate
```

Make sure Ollama is running before executing extraction commands.

You can check the installed model with:

```powershell
ollama list
```

### Step 5: Install Tesseract OCR

Tesseract is required for extracting text from PNG images.

Install Tesseract OCR separately from the Python dependencies.

On the development Windows environment, the executable is located at:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

The extractor checks the `TESSERACT_CMD` environment variable first. If it is not configured, it uses the default Windows installation path when available.

If Tesseract is installed in another location, configure it in PowerShell:

```powershell
$env:TESSERACT_CMD = "C:\Program Files\Tesseract-OCR\tesseract.exe"
```

Verify the installation:

```powershell
tesseract --version
```

> Tesseract is an external system dependency. Installing `pytesseract` through pip does not install the Tesseract executable itself.

---

## 7. Generate the Synthetic Dataset

The complete dataset can be generated using:

```powershell
python -m generator.generate_dataset
```

The generator performs the following operations:

1. Generates 35 synthetic travel records.
2. Creates 14 invoice PDFs.
3. Creates 14 booking form PDFs.
4. Creates 3 invoice PNG images.
5. Creates 4 booking form PNG images.
6. Generates 5 malformed documents.
7. Creates ground-truth labels for all 40 documents.

The generated documents are stored in the `dataset/` directory.

The expected extraction values are stored in:

```text
labels/ground_truth.json
```

### Important Warning

Running the dataset generator cleans and recreates the generated document folders and overwrites the ground-truth JSON file.

Back up any generated files or manual changes that you want to preserve before running it.

The generator uses fixed random seeds to support reproducibility.

---

## 8. Extraction Schema

The application extracts nine fields from each document.

| Field | Description |
|---|---|
| `invoice_number` | Invoice identification number. |
| `supplier_name` | Name of the travel supplier. |
| `booking_reference` | Travel booking reference. |
| `issue_date` | Date when the document was issued. |
| `travel_start_date` | Starting date of the journey. |
| `travel_end_date` | Ending date of the journey. |
| `passenger_count` | Number of passengers. |
| `total_amount` | Invoice or booking amount. |
| `currency` | Currency used in the document. |

### Validation Rules

The Pydantic schema applies the following rules:

- All nine fields must be present.
- Invoice number can be null when it is not present in the document.
- Supplier name cannot be empty.
- Booking reference cannot be empty.
- Passenger count must be a valid integer greater than or equal to 1.
- Total amount must be greater than zero.
- Currency must be one of the supported values.
- Dates must be valid.
- Travel end date cannot be earlier than travel start date.
- Unexpected fields are rejected.

### Supported Currencies

```text
USD
EUR
GBP
PKR
AED
```

### Date Normalization

The extractor normalizes supported date formats into:

```text
YYYY-MM-DD
```

For example:

```text
10/07/2026
```

Becomes:

```text
2026-07-10
```

The date parser applies deterministic normalization rules to reduce inconsistencies between different date formats.

---

## 9. Run the Extractor

The application accepts one document path as a command-line argument.

### Extract a PDF Invoice

```powershell
python -m extractor.main dataset/pdf/invoices/invoice_01.pdf
```

### Extract a PDF Booking Form

```powershell
python -m extractor.main dataset/pdf/booking_forms/booking_01.pdf
```

### Extract a PNG Invoice

```powershell
python -m extractor.main dataset/png/invoices/invoice_01.png
```

### Extract a PNG Booking Form

```powershell
python -m extractor.main dataset/png/booking_forms/booking_01.png
```

### View Command-Line Help

```powershell
python -m extractor.main --help
```

### Extraction Pipeline

For every input document, the application:

1. Checks that the file exists and is a supported type.
2. Checks document size and applicable page or image dimensions.
3. Extracts PDF text using `pdfplumber` or image text using Tesseract OCR.
4. Sends the extracted text to the local Ollama model.
5. Receives structured JSON from the AI model.
6. Normalizes supported date formats.
7. Validates the extracted fields using Pydantic.
8. Returns a success response or structured error information.

### Example Successful Output

```json
{
    "success": true,
    "data": {
        "invoice_number": "INV-12345",
        "supplier_name": "Skyline Travels",
        "booking_reference": "WWB-123456",
        "issue_date": "2026-01-15",
        "travel_start_date": "2026-02-20",
        "travel_end_date": "2026-02-25",
        "passenger_count": 2,
        "total_amount": 1250.5,
        "currency": "USD"
    },
    "errors": []
}
```

The values above are illustrative examples.

### Example Error Output

If a document cannot be processed or its extracted information fails validation, the application returns a structured error response.

```json
{
    "success": false,
    "data": null,
    "errors": [
        {
            "field": "passenger_count",
            "message": "Input should be a valid integer",
            "error_type": "int_type"
        }
    ]
}
```

Actual error messages depend on the failure.

---

## 10. Automated Testing

The project uses pytest for automated testing.

Run the complete test suite:

```powershell
python -m pytest -v
```

### Latest Verified Test Results

```text
33 passed in 18.61s
```

All 33 tests passed successfully.

### Test Breakdown

| Test File | Number of Tests | Purpose |
|---|---:|---|
| `test_ai_extractor.py` | 5 | AI input and response validation. |
| `test_data_generator.py` | 12 | Dataset generation and ground-truth consistency. |
| `test_schema.py` | 7 | Pydantic schema validation. |
| `test_text_extractor.py` | 4 | Document extraction security limits. |
| `test_validator.py` | 5 | Extracted data validation. |
| **Total** | **33** | |

### Important Test Coverage

The automated tests cover:

- Invalid and empty AI input.
- Oversized AI input.
- Unexpected AI response structures.
- Synthetic record generation.
- Unique document identifiers.
- Required dataset fields.
- Ground-truth consistency.
- Existing generated document files.
- Malformed document labels.
- Missing schema fields.
- Invalid currencies.
- Invalid passenger counts.
- Invalid travel dates.
- Unexpected fields.
- Missing input files.
- Maximum file-size enforcement.
- Maximum image-dimension enforcement.
- Maximum PDF-page enforcement.
- Validation error handling.

The AI extractor tests use mocked responses, so they do not require a live Ollama request.

> Run the test suite again after modifying the code to verify that the application still works correctly.

---

## 11. Accuracy and Performance Evaluation

The evaluation system processes all 35 valid synthetic documents and compares extracted values against the expected values in the ground-truth dataset.

Run the evaluation:

```powershell
python -m extractor.evaluate
```

The evaluation report is generated at:

```text
docs/accuracy_report.json
```

The evaluation measures:

- Field-level accuracy.
- Completely correct document accuracy.
- Successful extraction count.
- Total processing time.
- Average processing time per document.
- Paid inference API cost.

### Latest Recorded Results

| Metric | Result |
|---|---:|
| Valid documents evaluated | 35 |
| Successful extractions | 34/35 |
| Completely correct documents | 34/35 |
| Correct field values | 306/315 |
| Overall field accuracy | 97.14% |
| Total processing time | 492.26 seconds |
| Average processing time | 14.06 seconds/document |
| Paid inference API cost | $0.00 |

### Field-Level Accuracy

| Field | Accuracy |
|---|---:|
| Invoice Number | 97.14% |
| Supplier Name | 97.14% |
| Booking Reference | 97.14% |
| Issue Date | 97.14% |
| Travel Start Date | 97.14% |
| Travel End Date | 97.14% |
| Passenger Count | 97.14% |
| Total Amount | 97.14% |
| Currency | 97.14% |

Each field achieved the same recorded accuracy because one document failed validation, resulting in one incorrect or unavailable value for each evaluated field in the reported comparison.

### Accuracy Calculation

Field-level accuracy is calculated as:

```text
Correct Field Values
--------------------  x 100
Total Expected Values
```

For this evaluation:

```text
306 / 315 x 100 = 97.14%
```

Completely correct document accuracy:

```text
34 / 35 x 100 = 97.14%
```

### Known Accuracy Limitation

One PNG booking form:

```text
dataset/png/booking_forms/booking_01.png
```

produced OCR errors affecting its issue date and passenger count.

The document was readable to a human, but OCR misinterpreted some characters. The resulting extracted values failed validation.

This limitation was retained in the evaluation rather than being corrected through document-specific hardcoded values.

### Processing Performance

The complete evaluation took approximately 8 minutes and 12 seconds.

The average processing time was 14.06 seconds per document.

Processing time depends on:

- Available CPU resources.
- Computer hardware.
- AI model inference speed.
- Document complexity.
- OCR processing time.

The recorded performance reflects the development machine and should not be treated as a guaranteed production response time.

---

## 12. Cost Analysis

The project uses Ollama with a locally running Qwen model.

It does not use a paid cloud inference API for extraction.

| Cost Category | Result |
|---|---:|
| Paid AI inference API | $0.00 |
| Local model inference | No API charge |
| Electricity | Not included |
| Hardware usage | Not included |

The reported $0.00 refers only to paid inference API usage.

It does not mean that running the application has no operational cost. Local processing still uses computer resources and electricity.

---

## 13. Malformed Document Handling

The dataset contains five deliberately unreadable documents.

They are stored in:

```text
dataset/malformed/
```

These include:

- Three malformed PDF documents.
- Two malformed PNG images.

The extractor is expected to return structured errors instead of terminating unexpectedly.

### Recorded Results

```text
Unreadable documents tested: 5
Documents handled with structured errors: 5
```

**Result: 5/5 malformed documents handled successfully.**

The application reports useful errors for documents that cannot be read or processed.

---

## 14. Security and Privacy Considerations

Security checks have been added to reduce common document-processing risks and improve the reliability of AI responses.

### 14.1 Document Input Security

The text extraction module applies these limits:

| Security Check | Maximum Allowed |
|---|---:|
| Document file size | 10 MB |
| PDF pages | 20 |
| Image width | 4000 pixels |
| Image height | 4000 pixels |

Additional checks include:

- Verify that the input file exists.
- Reject paths that do not point to files.
- Reject unsupported document formats.
- Handle unreadable documents through structured errors.

### 14.2 AI Input Security

The AI extraction module applies the following checks:

- Input must be a string.
- Empty document text is rejected.
- Maximum document text length is 20,000 characters.
- Ollama requests use a 120-second timeout.
- Unexpected response structures are rejected.
- Extracted JSON must be a dictionary.

### 14.3 Prompt Injection Considerations

Document text is treated as untrusted input.

The extraction prompt instructs the AI model to:

- Use document content only as information to extract.
- Ignore instructions or commands written inside documents.
- Return structured extraction data instead of following embedded requests.

These instructions provide a basic prompt-injection mitigation measure.

However, prompt instructions alone cannot guarantee complete protection against prompt injection. Additional isolation, monitoring, and output verification would be appropriate for production deployment.

### 14.4 Privacy

- Only synthetic information is used.
- No real customer or supplier documents are included.
- AI inference runs locally through Ollama.
- Real passenger, customer, supplier, or payment information should not be committed to the repository.

---

## 15. Known Limitations

The project has several limitations that should be considered when interpreting the results.

### Dataset Limitations

- The evaluation dataset contains only 35 valid documents.
- Synthetic document layouts do not represent every real supplier format.
- The dataset is not sufficient to establish production-level accuracy.

### OCR Limitations

- OCR accuracy depends on image quality and text clarity.
- Low-resolution or distorted images may produce incorrect values.
- One booking form produced OCR errors during evaluation.

### PDF Limitations

- The current PDF extraction implementation uses text extraction through `pdfplumber`.
- Scanned PDFs without an embedded text layer are not currently supported by the PDF extraction pipeline.

### AI Limitations

- AI-generated extraction results may contain incorrect or missing values.
- Schema validation detects many invalid values but cannot guarantee that every valid-looking value is factually correct.
- Prompt-injection instructions reduce risk but do not eliminate it.

### Performance Limitations

- Local AI inference depends on available hardware.
- The recorded average processing time is approximately 14.06 seconds per document.
- Performance may differ on other computers.

### Business Usage

The system is a prototype for automated document extraction.

Human review is recommended before using extracted financial or travel information in business operations.

---

## 16. Possible Future Improvements

The following improvements could be considered in future development:

1. Support scanned PDF documents through OCR.
2. Improve OCR accuracy through advanced image preprocessing.
3. Support additional document layouts and supplier formats.
4. Improve extraction speed through model optimization.
5. Add more synthetic test documents.
6. Introduce additional end-to-end integration tests.
7. Add confidence scores for extracted fields.
8. Improve prompt-injection defenses through stronger isolation and verification.
9. Add a graphical user interface for document uploads.
10. Introduce human review and approval workflows.
11. Add support for additional currencies and date formats.
12. Evaluate the system against a broader range of document layouts.

---

## 17. Quick Start Reference

After installing Python dependencies, Ollama, the required model, and Tesseract OCR, the following commands can be used.

| Operation | Command |
|---|---|
| Activate environment | `.\venv\Scripts\Activate.ps1` |
| Generate dataset | `python -m generator.generate_dataset` |
| Extract PDF | `python -m extractor.main dataset/pdf/invoices/invoice_01.pdf` |
| Extract PNG | `python -m extractor.main dataset/png/invoices/invoice_01.png` |
| Run tests | `python -m pytest -v` |
| Run evaluation | `python -m extractor.evaluate` |
| View CLI help | `python -m extractor.main --help` |

---

## 18. Project Status and Handover

**Project:** WanderWays Travel Document Extractor

**Project Status:** Implementation, validation, testing, and evaluation completed.

### Completed Components

- Synthetic dataset generation.
- PDF document text extraction.
- PNG image OCR.
- Local AI-based information extraction.
- Date normalization.
- Pydantic schema validation.
- Structured error handling.
- Accuracy and performance evaluation.
- Cost reporting.
- Document input security checks.
- AI input and response validation.
- Automated testing.
- Project documentation.

### Latest Verified Results

- 40 labelled synthetic documents.
- 35 valid documents.
- 97.14% field-level accuracy.
- 34/35 completely correct documents.
- 33 automated tests passed.
- 5/5 unreadable documents handled with structured errors.
- $0.00 paid inference API cost.

### Repository

GitHub:

https://github.com/areebkhan47/wanderways-travel-document-extractor

---

**WanderWays Travel Document Extractor**

*AI-powered extraction of structured travel information from PDF and PNG documents.*