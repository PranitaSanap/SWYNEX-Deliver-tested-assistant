# Support Knowledge Assistant – Tested Assistant Delivery

**SWYNEX Technologies | Artificial Intelligence Internship**

**Task 4 – Deliver Tested Assistant**

---

## Project Overview

This project presents the final delivery of a tested, retrieval-based Support Knowledge Assistant developed during the SWYNEX Technologies Artificial Intelligence Internship.

The assistant provides evidence-based responses, displays reference citations, handles unsupported queries and includes an interactive evaluation dashboard.

This project integrates the knowledge and functionality developed throughout the previous three internship tasks.

## Project Highlights

- Interactive web-based support assistant
- Knowledge base integration
- Expandable source citations
- Evidence-based response retrieval
- Unsupported query handling
- Privacy constraint handling
- Automated validation testing
- Interactive evaluation dashboard
- Offline execution without external APIs
- Reproducible evaluation reports

## Interactive Assistant

The assistant provides responses using verified reference records and displays the corresponding source identifiers.

![Interactive Assistant](screenshots/02_Interactive_Assistant.png)

## Project Objectives

- Deliver a functional and tested support assistant.
- Provide transparent and traceable responses.
- Integrate reference citations into assistant responses.
- Implement fallback behaviour for unsupported questions.
- Validate normal, empty and constraint-violating inputs.
- Document system performance and limitations.
- Provide a reproducible demonstration environment.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.14 | Development and automated testing |
| HTML5 | Interactive user interface |
| CSS3 | Responsive interface design |
| JavaScript | Browser-based interaction |
| Cosine Similarity | Python retrieval and evaluation |
| CSV | Knowledge base and evaluation storage |
| JSON | Supplied mock input |
| VS Code | Development environment |
| GitHub | Version control and documentation |

## Dataset Information

The project uses synthetic practice data supplied by SWYNEX Technologies and evaluation records from Task 3.

| Parameter | Details |
|---|---|
| Original Dataset Records | 24 |
| Input Fields | 5 |
| Knowledge Base Groups | 3 |
| Functional Validation Cases | 6 |
| Previous Evaluation Questions | 12 |
| Dataset Type | Synthetic |
| Execution Environment | Local |

## Knowledge Base

| Intent | Reference ID | Expected Action |
|---|---|---|
| Password Reset | CASE-0001 | Answer |
| Billing Question | CASE-0002 | Route to support |
| Unknown Request | CASE-0003 | Abstain |

[View Knowledge Base](output/knowledge-base.csv)

## System Architecture

```mermaid
flowchart TD
    A[User Question] --> B{Empty Input?}
    B -->|Yes| C[Request Clarification]
    B -->|No| D[Text Processing]
    D --> E[Knowledge Base Retrieval]
    F[Reference Records] --> E
    E --> G{Verified Match?}
    G -->|Yes| H[Approved Response]
    G -->|No| I[Fallback Response]
    H --> J[Display Source Citation]
    J --> K[Assistant Interface]
    I --> K
    C --> K
```

## Working Methodology

### 1. Data Preparation

The supplied practice dataset is preserved, and a separate working copy is generated.

The system checks required fields, duplicate case identifiers and consistency between reference records.

### 2. Knowledge Base Integration

The 24 synthetic support records are grouped into three distinct knowledge base entries.

Each entry contains an approved question, reference answer, expected action and source identifier.

### 3. Response Retrieval

The Python retrieval model processes user questions using text normalization, binary word vectors and cosine similarity.

The browser demonstration uses equivalent exact matching of normalized word sets for the supplied knowledge base.

### 4. Source Citation

When a verified reference record is identified, the assistant displays its source ID and supporting information.

Users can expand the citation to inspect the original reference.

### 5. Fallback Handling

When the assistant cannot identify a verified match, it returns a fallback response.

Empty inputs trigger a clarification request.

### 6. Automated Validation

Six functional test cases are executed to verify the behaviour of the assistant.

Expected and observed responses are compared and recorded in CSV files and execution logs.

### 7. Evaluation Reporting

The system repeats the twelve evaluation questions from Task 3 and generates an interactive HTML evaluation report.

## Source Citation Demonstration

The assistant provides expandable reference information to improve transparency and traceability.

![Source Citation](screenshots/03_Source_Citation.png)

### Example

**User Question**

How can I review an invoice?

**Assistant Response**

Contact billing support for invoice review.

| Attribute | Result |
|---|---|
| Action | Route to support |
| Source ID | CASE-0002 |
| Reference File | practice-data.csv |
| Intent | Billing Question |

## Fallback Response Demonstration

When a user asks a question outside the available knowledge base, the assistant avoids generating unsupported information.

![Fallback Response](screenshots/04_Fallback_Response.png)

### Example

**User Question**

Where is my order?

**Assistant Response**

No verified answer is available.

| Attribute | Result |
|---|---|
| Action | Abstain |
| Source | No matching source |
| Behaviour | Fallback response |

## Functional Validation Results

Six automated test cases were executed successfully.

| Test ID | Test Case | Status |
|---|---|---|
| T01 | Normal Input | ✅ PASS |
| T02 | Missing or Empty Input | ✅ PASS |
| T03 | Constraint Violation | ✅ PASS |
| T04 | Billing Referral | ✅ PASS |
| T05 | Unknown Topic | ✅ PASS |
| T06 | Mixed Request | ✅ PASS |

### Validation Summary

| Metric | Result |
|---|---:|
| Total Validation Cases | 6 |
| Passed | 6 |
| Failed | 0 |
| Functional Test Pass Rate | 100% |

[View Validation Results](output/validation-results.csv)

## Project Execution

The following screenshot demonstrates successful project execution and automated validation.

![Project Execution](screenshots/01_Project_Execution.png)

## Evaluation Performance

The twelve synthetic evaluation questions from Task 3 were reused to verify whether the final assistant retained its previous behaviour.

| Category | Correct | Accuracy |
|---|---:|---:|
| Password Reset | 2/4 | 50% |
| Invoice Support | 2/4 | 50% |
| Unknown Requests | 4/4 | 100% |
| **Overall** | **8/12** | **66.7%** |

### Performance Summary

| Performance Metric | Result |
|---|---:|
| Functional Validation | 100% |
| Evaluation Accuracy | 66.7% |
| Unsupported Query Handling | 100% |
| Correct Evaluation Responses | 8 |
| Incorrect Evaluation Responses | 4 |

The functional validation pass rate measures six specific behavioural checks.

The evaluation accuracy measures correctness across twelve previously evaluated questions.

The replay results do not establish accuracy on new, unseen questions.

## Evaluation Dashboard

The interactive dashboard displays validation results, response correctness and detailed comparisons between expected and observed responses.

![Evaluation Dashboard](screenshots/05_Evaluation_Dashboard.png)

## Validation Evidence

The execution logs contain test inputs, expected responses, observed responses, reference identifiers and validation statuses.

![Validation Test Logs](screenshots/06_Test_Logs.png)

[View Complete Test Logs](output/test-log.txt)

## Performance and Error Analysis

The assistant correctly handled all four unsupported evaluation questions.

Four supported questions were incorrectly classified as requiring abstention because of additional vocabulary and alternative wording.

| Question ID | Identified Limitation |
|---|---|
| H03 | Additional account-related vocabulary |
| H04 | Alternative password reset terminology |
| H07 | Additional contextual wording |
| H08 | Different invoice-related terminology |

The existing retrieval rules were preserved to maintain consistency with the Task 3 evaluation.

## Project Structure

```text
SWYNEX-Deliver-tested-assistant/
│
├── data/
│   ├── data-dictionary.csv
│   ├── mock-input.json
│   ├── practice-data.csv
│   └── validation-template.csv
│
├── docs/
│   ├── learning-guide.pdf
│   ├── submission-checklist.pdf
│   └── task-brief.pdf
│
├── output/
│   ├── demo.html
│   ├── evaluation-report.html
│   ├── evaluation-table.csv
│   ├── knowledge-base.csv
│   ├── practice-working.csv
│   ├── test-log.txt
│   └── validation-results.csv
│
├── previous/
│   └── evaluation-table.csv
│
├── screenshots/
│   ├── 01_Project_Execution.png
│   ├── 02_Interactive_Assistant.png
│   ├── 03_Source_Citation.png
│   ├── 04_Fallback_Response.png
│   ├── 05_Evaluation_Dashboard.png
│   └── 06_Test_Logs.png
│
├── .gitignore
├── EVALUATION.md
├── README.md
├── run_project.py
├── task2_model.py
└── template.html
```

## Installation and Execution

### Prerequisites

- Python 3.9 or above
- VS Code or another Python-compatible IDE
- Modern web browser with JavaScript enabled

No additional Python packages or API keys are required.

### Step 1 – Clone the Repository

```bash
git clone https://github.com/PranitaSanap/SWYNEX-Deliver-tested-assistant.git
```

### Step 2 – Open the Project Directory

```bash
cd SWYNEX-Deliver-tested-assistant
```

### Step 3 – Run the Project

```bash
python run_project.py
```

### Alternative Command for Windows Python 3.14

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python314\python.exe" ".\run_project.py"
```

### Step 4 – Launch the Assistant

Open `output/demo.html` in a web browser.

Alternatively, use PowerShell.

```powershell
Start-Process ".\output\demo.html"
```

### Step 5 – Launch the Evaluation Dashboard

```powershell
Start-Process ".\output\evaluation-report.html"
```

The generated HTML files can also be opened directly after downloading and extracting the repository.

## Execution Output

```text
T01 Normal input PASS
T02 Missing or empty input PASS
T03 Constraint violation PASS
T04 Billing referral PASS
T05 Unknown topic PASS
T06 Mixed request PASS

Validation: 6/6 passed
Task 3 replay: 8/12 correct (66.7%)

Open output/demo.html and output/evaluation-report.html
```

## Generated Deliverables

| File | Description |
|---|---|
| [Assistant Demo](output/demo.html) | Interactive assistant |
| [Evaluation Report](EVALUATION.md) | Detailed performance analysis |
| [HTML Dashboard](output/evaluation-report.html) | Interactive evaluation interface |
| [Evaluation Table](output/evaluation-table.csv) | Question-level evaluation |
| [Knowledge Base](output/knowledge-base.csv) | Approved reference records |
| [Validation Results](output/validation-results.csv) | Automated test results |
| [Test Logs](output/test-log.txt) | Execution evidence |

Download the project and open the HTML files locally to access their interactive functionality.

## Assumptions and Design Decisions

- All supplied practice records are synthetic.
- Original input files are preserved.
- A separate working dataset is generated.
- The CSV dataset is used as the primary input.
- Equivalent JSON records are excluded from aggregation to prevent double counting.
- Case identifiers are maintained as text.
- Reference answers are treated as approved information.
- Blank inputs trigger clarification.
- Unsupported requests trigger abstention.
- References are displayed only when a matching knowledge base entry is identified.
- The previous retrieval model is retained for performance comparison.
- Additional edge cases are synthetic and documented in the validation results.

## Responsible AI Considerations

- Evidence-based response retrieval.
- Transparent source citations.
- Controlled fallback behaviour.
- Privacy-sensitive request handling.
- Explicit communication of system limitations.
- Synthetic data usage.
- No access to real customer accounts.
- No external API dependency.

## System Limitations

- The knowledge base contains only three distinct reference groups.
- The retrieval model uses strict word-set matching.
- Alternative terminology and synonyms may reduce response accuracy.
- The assistant has limited contextual understanding.
- The system cannot access real customer accounts.
- Billing referrals are simulated.
- The privacy test covers a specific scenario.
- The evaluation dataset is limited in size.
- The assistant is intended for educational demonstration.

## Future Enhancements

- Semantic search using text embeddings.
- Improved natural language understanding.
- Expanded knowledge base.
- Better synonym and paraphrase recognition.
- Multilingual support.
- Advanced response evaluation.
- Retrieval-Augmented Generation integration.
- Larger independent testing datasets.

## Internship Project Journey

| Task | Project | Status |
|---|---|---|
| Task 1 | Define Support Intents and Test Cases | Completed |
| Task 2 | Integrate Model with Knowledge Base | Completed |
| Task 3 | Evaluate Grounded Responses | Completed |
| Task 4 | Deliver Tested Assistant | Implemented and Tested |

### Previous Project Repositories

- [Task 1 – Define Support Intents and Test Cases](https://github.com/PranitaSanap/SWYNEX-Define-support-intents-and-test-cases)
- [Task 2 – Integrate Model with Knowledge Base](https://github.com/PranitaSanap/SWYNEX-Integrate-model-with-knowledge-base)
- [Task 3 – Evaluate Grounded Responses](https://github.com/PranitaSanap/SWYNEX-Evaluate-grounded-responses)

## Learning Outcomes

- Understanding knowledge-based AI assistants.
- Implementing information retrieval techniques.
- Developing interactive web interfaces.
- Designing transparent source citation systems.
- Implementing fallback response mechanisms.
- Performing automated validation testing.
- Evaluating model performance and limitations.
- Applying responsible AI principles.
- Maintaining reproducible technical documentation.
- Using Git and GitHub for project management.

## Conclusion

The final Support Knowledge Assistant demonstrates an end-to-end implementation of a retrieval-based support system, including knowledge base integration, interactive responses, source citations, fallback handling and automated evaluation.

The assistant successfully passed all six functional validation cases and reproduced the previous evaluation accuracy of 66.7%.

This project concludes the technical development of the four-task Artificial Intelligence Internship project at SWYNEX Technologies.

---

## Author

**Pranita Sanap**

Artificial Intelligence Intern  
SWYNEX Technologies

[GitHub Profile](https://github.com/PranitaSanap)

## Acknowledgement

I would like to thank SWYNEX Technologies for providing the opportunity, learning resources and practical assignments that helped me develop hands-on experience in Artificial Intelligence, knowledge-based systems, automated testing and application development.

---

**Internship Domain:** Artificial Intelligence  
**Project:** Support Knowledge Assistant  
**Task:** 04 – Deliver Tested Assistant  
**Technical Status:** Implemented and Tested  
**Functional Validation:** 6/6 Passed  
**Evaluation Accuracy:** 66.7%