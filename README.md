# WanderWays Travel Document Extractor

An AI-powered document extraction system designed for WanderWays Travel. The project automates the extraction of structured information from synthetic supplier invoices and travel booking forms.

The system supports PDF and PNG documents, uses a locally running AI model to extract information, validates extracted fields using Pydantic, and evaluates extraction accuracy against labelled ground-truth data.

**Important:** This project uses synthetic documents only. No real customer or supplier paperwork is used.

## 1. Project Objectives

The main objectives are:

- Generate realistic synthetic travel invoices and booking forms.
- Extract structured information from PDF and PNG documents.
- Use a local AI model for information extraction.
- Validate extracted data against a defined JSON schema.
- Handle unreadable and malformed documents safely.
- Measure extraction accuracy and processing time.
- Document system limitations, security considerations, and operating instructions.

## 2. Dataset Summary

The project contains 40 labelled sample documents.

| Document Category | PDF | PNG | Total |
|---|---:|---:|---:|
| Invoices | 14 | 3 | 17 |
| Booking Forms | 14 | 4 | 18 |
| Unreadable Documents | 3 | 2 | 5 |
| **Total** | **31** | **9** | **40** |

The dataset contains:

- 35 valid synthetic documents.
- 28 PDF documents.
- 7 phone-style PNG images.
- 5 deliberately malformed or unreadable documents.

All records contain fictional travel information.

## 3. Project Structure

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
|
|-- docs/
|   |-- accuracy_report.json
|
|-- requirements.txt
|-- .gitignore
|-- README.md
```

### Important Files

| File | Purpose |
|---|---|
| `generator/data_generator.py` | Generates synthetic travel records and ground-truth labels. |
| `generator/document_generator.py` | Generates PDF, PNG, and malformed documents. |
| `generator/generate_dataset.py` | Coordinates complete dataset generation. |
| `extractor/schema.py` | Defines the Pydantic data schema. |
| `extractor/text_extractor.py` | Extracts text from PDFs and PNG images. |
| `extractor/ai_extractor.py` | Sends document text to the local AI model. |
| `extractor/validator.py` | Validates extracted information. |
| `extractor/date_parser.py` | Normalizes supported date formats. |
| `extractor/main.py` | Runs the extraction pipeline for one document. |
| `extractor/evaluate.py` | Evaluates extraction performance against ground truth. |
| `labels/ground_truth.json` | Stores expected values for generated documents. |
| `docs/accuracy_report.json` | Stores evaluation results. |

## 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11 | Main programming language. |
| Faker | Generates synthetic travel information. |
| ReportLab | Generates PDF documents. |
| Pillow | Image processing and preprocessing. |
| pdfplumber | Extracts text from PDF documents. |
| Tesseract OCR | Recognizes text in PNG images. |
| pytesseract | Connects Python with Tesseract OCR. |
| Ollama | Runs the local AI model. |
| Qwen 2.5 1.5B | Extracts structured information from document text. |
| Pydantic | Validates extracted data. |
| pytest | Runs automated tests. |

## 5. Installation and Setup

### Requirements

- Python 3.11 or later.
- pip.
- Git.
- Ollama.
- Tesseract OCR for PNG image extraction.

### Clone the Repository

```powershell
git clone https://github.com/areebkhan47/wanderways-travel-document-extractor.git

cd wanderways-travel-document-extractor
```

### Create a Virtual Environment

```powershell
python -m venv venv
```

Activate it:

```powershell
.\venv\Scripts\Activate.ps1
```

### Install Python Dependencies

```powershell
pip install -r requirements.txt
```

### Install and Configure Ollama

Install Ollama and download the model used by the project:

```powershell
ollama pull qwen2.5:1.5b
```

The extractor communicates with the local Ollama API at:

```text
http://localhost:11434/api/generate
```

Make sure Ollama is running before executing extraction commands.

### Install Tesseract OCR

PNG extraction uses Tesseract OCR through `pytesseract`.

On Windows, install Tesseract OCR and ensure the executable is available at the path configured in:

```text
extractor/text_extractor.py
```

The current project configuration uses:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

If Tesseract is installed elsewhere, update the configured path.

## 6. Generate the Dataset

Generate the complete synthetic dataset using:

```powershell
python -m generator.generate_dataset
```

This command:

1. Generates 35 synthetic travel records.
2. Creates 28 PDF documents.
3. Creates 7 phone-style PNG documents.
4. Generates 5 malformed documents.
5. Creates ground-truth labels for all 40 documents.
6. Saves the labels in `labels/ground_truth.json`.

**Important:** Running the generator cleans and recreates the generated document folders and overwrites the ground-truth JSON file. Back up any files you want to preserve before running it.

The generator uses fixed random seeds to support reproducibility.

## 7. Extraction Schema and Validation

The extractor produces nine fields for each document.

| Field | Description | Validation |
|---|---|---|
| `invoice_number` | Invoice identification number. | String or null. |
| `supplier_name` | Name of the travel supplier. | Required, non-empty string. |
| `booking_reference` | Travel booking reference. | Required, non-empty string. |
| `issue_date` | Document issue date. | Valid date. |
| `travel_start_date` | Journey starting date. | Valid date. |
| `travel_end_date` | Journey ending date. | Valid date, not before travel start date. |
| `passenger_count` | Number of passengers. | Integer greater than or equal to 1. |
| `total_amount` | Invoice or booking amount. | Positive numeric value. |
| `currency` | Currency code. | USD, EUR, GBP, PKR, or AED. |

### Validation Rules

The Pydantic schema applies these rules:

- All nine fields must be present.
- `invoice_number` can be null when the document does not contain an invoice number.
- Supplier name and booking reference cannot be empty.
- Passenger count must be a valid integer of at least 1.
- Total amount must be greater than zero.
- Currency must belong to the supported currency list.
- Dates must be valid.
- Travel end date cannot be earlier than travel start date.
- Unexpected fields are rejected.

Extracted dates are normalized into:

```text
YYYY-MM-DD
```

The validator returns either validated structured data or a list of field-level errors.

## 8. Run the Extractor

The extractor accepts one document path as a command-line argument.

### Example: PDF Invoice

```powershell
python -m extractor.main dataset/pdf/invoices/invoice_01.pdf
```

### Example: PNG Invoice

```powershell
python -m extractor.main dataset/png/invoices/invoice_01.png
```

The pipeline performs these operations:

1. Reads the input document.
2. Extracts text using PDF text extraction or image OCR.
3. Sends the extracted text to the local AI model.
4. Normalizes supported date formats.
5. Validates the extracted fields.
6. Prints a structured JSON result.

### Successful Output Structure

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

### Error Output Structure

If a document cannot be processed or its extracted information fails validation, the extractor returns:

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

## 9. Automated Testing

Run the test suite using:

```powershell
python -m pytest -v
```

The last verified test run contained 24 passing tests covering:

- Synthetic dataset generation.
- Document type distribution.
- Unique document identifiers.
- Required dataset fields.
- Ground-truth consistency.
- Document file existence.
- Malformed document labels.
- Pydantic schema validation.
- Missing required fields.
- Invalid currencies.
- Invalid passenger counts.
- Invalid travel dates.
- Unexpected fields.
- Validator error handling.

**Last verified test status: 24 passed, 0 failed.**

Run the tests again after making code changes to confirm the current test status.

## 10. Extraction Accuracy and Performance

The evaluation script processes all 35 valid synthetic documents and compares extracted values against the ground-truth labels.

Run:

```powershell
python -m extractor.evaluate
```

The evaluation report is saved to:

```text
docs/accuracy_report.json
```

### Latest Recorded Results

| Metric | Result |
|---|---:|
| Valid documents evaluated | 35 |
| Successful extractions | 34/35 |
| Completely correct documents | 34/35 |
| Overall field accuracy | 97.14% |
| Correct field values | 306/315 |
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

### Known Accuracy Limitation

One PNG booking form (`booking_01.png`) produced OCR errors affecting its issue date and passenger count.

The document was readable to a human, but the OCR system misinterpreted some characters. Validation correctly rejected the resulting invalid values.

This limitation is included in the evaluation rather than being corrected with document-specific hardcoded values.

### Processing Cost

The project uses a locally running Ollama model rather than a paid inference API.

Therefore:

- Paid inference API cost: $0.00.
- Electricity costs are not included.
- Local hardware costs are not included.

Processing time depends on the computer's hardware and system workload. The recorded average is specific to the machine used for evaluation.

## 11. Malformed Document Handling

The dataset includes five deliberately unreadable documents.

They are stored under:

```text
dataset/malformed/
```

The extractor is expected to return structured error results rather than crash when processing these files.

In the latest verified test:

**5 out of 5 unreadable documents were handled with structured errors.**

## 12. Privacy, Security, and Quality Considerations

### Privacy

- Only synthetic information is used.
- No real customer or supplier documents are included.
- No real passenger or payment information should be committed to the public repository.

### Security Considerations

- The system checks whether an input document exists.
- Unsupported file formats are rejected.
- Malformed documents are handled through error responses.
- AI inference is performed through a local Ollama service.
- Error messages should be reviewed before exposing them in a public application because they may contain local file paths.

### Quality Limitations

- The dataset contains only 35 valid documents.
- Generated layouts do not represent every supplier's document format.
- OCR performance depends on image quality, text clarity, and document layout.
- Scanned PDFs are not currently supported by the PDF text extraction implementation.
- The system has not been validated on real-world supplier paperwork.
- The measured accuracy should not be treated as a guarantee of production performance.

Human review is recommended before using extracted financial or travel information in business operations.



**Project:** WanderWays Travel Document Extractor

**Current Milestone:** Task 2 — AI Extraction, Schema Validation, and Accuracy Evaluation

**Repository:** areebkhan47/wanderways-travel-document-extractor