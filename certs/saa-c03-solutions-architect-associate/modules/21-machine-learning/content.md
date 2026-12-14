# Machine Learning Services

## Exam relevance

- SAA-C03 does not test data science. It tests whether you can **pick the right managed AI
  service for a business need** and **fit it into a resilient, decoupled architecture**.
- **Task 2.1 (scalable and loosely coupled architectures):** S3 events, SQS, SNS, Step Functions
  and Lambda around AI API calls; asynchronous jobs (Textract, Transcribe) that notify through SNS.
- **Task 2.2 (highly available and fault-tolerant architectures):** SageMaker AI endpoints with
  multiple instances across AZs and auto scaling; retries and dead-letter queues around AI calls.
- **Task 3.5 (data ingestion and transformation):** turning unstructured data (images, audio,
  documents, text) into structured data that can be stored and queried.
- The usual question is "Which service should be used to ...?" with look-alike distractors
  (Transcribe vs Polly, Textract vs Rekognition, Comprehend vs Translate).
- In scope per the exam guide: Comprehend, Lex, Polly, Rekognition, SageMaker AI, Textract,
  Transcribe, Translate. **Amazon Personalize is out of scope** (distractor only). Kendra and
  Connect are not listed, so they appear here only as background and distractors.

## Core concepts

### Amazon Rekognition (images and video)

- Pre-trained computer vision through an API: object and scene **labels**, **text in images**,
  **face detection and analysis** (age range, emotions, glasses...), **face comparison and
  search** against your own **face collections**, **celebrity recognition**, **content
  moderation**, PPE detection, and **Custom Labels** to train on your own images.
- **Content moderation:** DetectModerationLabels returns labels for inappropriate, unwanted or
  offensive content with confidence scores. You set a **minimum confidence threshold**: raise it
  to reduce false positives, lower it to catch more content. Flag borderline items for manual
  review. Used by social media, broadcast media, advertising and e-commerce for compliance.
- Video analysis on stored video in S3 is asynchronous: start a job, get completion through SNS.
- Typical integration: S3 upload → event → Lambda → Rekognition → store labels in DynamoDB /
  OpenSearch.
- APIs have per-Region TPS quotas, so high volumes should be buffered with SQS.

### Amazon Transcribe (speech to text)

- Automatic speech recognition (ASR) using deep learning. Batch jobs on audio in S3, or
  **streaming** transcription in real time.
- **PII redaction** automatically removes personally identifiable information (names, card
  numbers, SSNs...) from transcripts.
- **Automatic language identification**, including multi-language audio.
- **Custom vocabularies** and custom language models for domain terms; speaker diarization;
  **Transcribe Call Analytics** for contact-center insights (sentiment, talk time, issues).
- Use cases: transcribing customer service calls, closed captions and subtitles, metadata for a
  searchable media archive.

### Amazon Polly (text to speech)

- Turns text into lifelike speech. Standard, neural, long-form and generative voices.
- **Pronunciation lexicons:** customize how words are pronounced, for example stylized words
  ("H4X0R" → "hacker") or acronyms ("AWS" → "Amazon Web Services"). Upload lexicons and reference
  them in SynthesizeSpeech.
- **SSML (Speech Synthesis Markup Language):** emphasize words, add pauses, phonetic
  pronunciation, breathing sounds, whispering, and the newscaster speaking style.
- SynthesizeSpeech returns audio synchronously; **StartSpeechSynthesisTask** creates long audio
  asynchronously and saves it to S3 (with optional SNS notification).

### Amazon Translate

- Neural machine translation. Localize websites, apps, documents and user content in real time
  or in batch.
- **Custom terminology** keeps brand names and technical terms translated consistently (or not
  translated). Parallel data customizes style. Batch translation jobs work on files in S3.

### Amazon Lex and Amazon Connect

- **Amazon Lex** (same technology as Alexa): build conversational chatbots and voice bots. ASR
  converts speech to text, natural language understanding recognizes **intents** and fills
  **slots**. A Lambda function can handle validation and fulfillment. Use Lex V2 (V1 is retired).
- **Amazon Connect** (background, not in the exam's listed services): cloud contact center.
  Receives calls, contact flows (IVR), integrates with CRM systems and with Lex bots and Lambda.
  Pay as you go, no upfront hardware.
- Pattern: phone call → Connect → Lex bot understands intent → Lambda → backend (for example,
  DynamoDB or a CRM) → response.

### Amazon Comprehend and Comprehend Medical

- **Comprehend:** fully managed, serverless natural language processing (NLP). Detects the
  **dominant language**, **entities** (people, places, brands, events, dates), **key phrases**,
  **sentiment** (positive, negative, neutral, mixed) and targeted sentiment, **syntax**
  (tokenization, parts of speech), **PII** detection, and **custom classification** and **custom
  entity recognition** trained on your labels.
- Use cases: analyze customer emails and reviews for sentiment, route support tickets by
  category, extract entities from documents.
- **Comprehend Medical:** NLP for unstructured clinical text (physician notes, discharge
  summaries, test results, case notes). Extracts medical conditions, medications, dosages,
  procedures; **DetectPHI** detects protected health information. HIPAA-eligible.
- Store documents in S3 for batch analysis; use real-time APIs for streaming text (for example
  from Kinesis via Lambda).

### Amazon SageMaker AI

- Fully managed service to **build, train and deploy custom ML models** (renamed from Amazon
  SageMaker to **Amazon SageMaker AI** in December 2024; "Amazon SageMaker" is now the umbrella
  for the unified data, analytics and AI platform with SageMaker Unified Studio).
- For developers and data scientists who need their own models, for example predicting churn,
  demand, fraud or exam scores from historical labeled data.
- Pieces the exam may mention: notebooks/Studio, built-in algorithms, training jobs
  (**Managed Spot Training** cuts training cost by up to 90%), model registry, and **inference
  options**:

| Inference option | Use when |
|---|---|
| Real-time endpoint | Low latency, steady traffic; deploy 2+ instances so they spread across AZs; auto scaling |
| Serverless Inference | Intermittent or unpredictable traffic, can tolerate cold starts, pay per use |
| Asynchronous Inference | Large payloads (up to 1 GB) or long processing (up to 1 hour), queued requests, can scale to zero |
| Batch Transform | Offline scoring of a whole dataset in S3, no persistent endpoint |

- **High availability:** a real-time endpoint with a single instance is a single point of
  failure. AWS recommends at least two instances; SageMaker AI distributes them across AZs.

### Amazon Kendra (background)

- ML-powered enterprise search: natural-language questions over documents (PDF, HTML, Word,
  PowerPoint, FAQs) in S3, SharePoint and other sources, extracting answers, learning from user
  feedback (incremental learning), and tunable relevance.
- Moved to **maintenance** (not available to new customers from 30 July 2026). Not in the
  SAA-C03 service list; treat it as a distractor.

### Amazon Personalize (out of scope)

- Real-time personalized recommendations, same technology as Amazon.com. **Out of scope** for
  SAA-C03. It can appear only as a distractor.

### Amazon Textract

- Extracts printed text, **handwriting**, and structured data from scanned documents, PDFs and
  images. Goes beyond OCR: **forms** (key-value pairs), **tables**, **queries** (ask for a
  specific field), and specialized APIs: **AnalyzeExpense** (invoices, receipts),
  **AnalyzeID** (passports, driver's licenses), **AnalyzeLending**.
- Synchronous APIs for single-page documents; asynchronous Start* APIs for multipage PDFs, with
  completion published to an SNS topic.
- Use cases: financial services (invoices, reports), healthcare (medical records, claims),
  public sector (tax forms, ID documents, passports).

## Decision tables

### Which AI service?

| The scenario needs to... | Service | Common wrong pick |
|---|---|---|
| Label objects/scenes in images or video, detect faces, moderate images | Rekognition | Textract |
| Extract text, forms, tables, handwriting from documents | Textract | Rekognition (only detects short text in images) |
| Convert speech/audio to text, captions | Transcribe | Polly |
| Convert text to spoken audio | Polly | Transcribe |
| Translate text between languages | Translate | Comprehend |
| Sentiment, entities, key phrases, language detection, classify text | Comprehend | Translate |
| Find PHI / medical entities in clinical notes | Comprehend Medical | Comprehend, Macie |
| Chatbot or voice bot with intents | Lex | Polly + Transcribe hand-built |
| Cloud call center | Connect (+ Lex) | Lex alone |
| Train and host a custom model | SageMaker AI | Rekognition Custom Labels (only images) |
| Recommendations | Personalize (out of scope) | |
| Natural-language enterprise document search | Kendra (maintenance) / OpenSearch | |

### Combining services

| Goal | Chain |
|---|---|
| Subtitles in another language | Transcribe → Translate |
| Spoken translation | Transcribe → Translate → Polly |
| Sentiment of multilingual reviews | Translate (if needed) → Comprehend |
| Call analytics | Transcribe (Call Analytics) → Comprehend |
| Searchable scanned archive | Textract → OpenSearch |
| Image search by content | Rekognition labels → DynamoDB/OpenSearch |

## Architecture patterns

### Event-driven image moderation (loosely coupled)

```
User upload --> S3 (uploads) --event--> SQS --> Lambda --> Rekognition DetectModerationLabels
                                          |                 |
                                        DLQ            safe? --> S3 (public) + DynamoDB metadata
                                                       unsafe/low confidence --> SNS --> reviewers
```

- SQS buffers bursts so Lambda stays within Rekognition TPS quotas (limit Lambda concurrency).
- A dead-letter queue catches failures for retry.

### Asynchronous document processing

```
S3 (scans) --> Lambda --> Textract StartDocumentAnalysis (NotificationChannel = SNS topic)
                                         |
                          SNS --> SQS --> Lambda GetDocumentAnalysis --> DynamoDB / OpenSearch
```

### Media pipeline orchestrated by Step Functions

```
S3 video --> Step Functions: Transcribe job --> Translate --> Comprehend --> store in S3 --> Athena / Quick
```

### Highly available model endpoint

```
API Gateway --> Lambda --> SageMaker AI real-time endpoint (2+ instances across AZs, auto scaling)
```

## Recent changes

- **Amazon SageMaker → Amazon SageMaker AI** (December 2024). Amazon SageMaker is now the
  umbrella platform (SageMaker Unified Studio).
- **Amazon Comprehend**: topic modeling, event detection and prompt safety classification are no
  longer available to new customers (from 30 April 2026). The slides list "organize text by
  topic"; AWS now points to Amazon Bedrock for that. Other Comprehend features are unchanged.
- **Amazon Rekognition**: people pathing was discontinued (31 October 2025). Streaming video
  events and bulk image analysis are no longer available to new customers (from 30 April 2026).
  Core image and stored-video APIs are unchanged.
- **Amazon Kendra** moved to maintenance: no new customers from 30 July 2026.
- **SageMaker AI features moving to maintenance** (30 July 2026): Augmented AI (A2I), Clarify,
  Debugger, Ground Truth, Model Monitor and others. Core build/train/deploy is unchanged.
- **Amazon Polly** added generative voices (2024). **Amazon Lex V1** reached end of support on 15 September 2025; use Lex V2.
- **Exam lag:** the current exam guide is v1.1 (29 October 2026). None of the answer keys in this
  module depends on the 2026 availability changes; deprecated features (Comprehend topic
  modeling, Kendra, A2I) are not used as correct answers.

## Exam traps

- **Transcribe vs Polly:** Transcribe = speech → text. Polly = text → speech.
- **Textract vs Rekognition:** documents, forms and tables → Textract. Photos and video →
  Rekognition (its text detection is for short text such as signs and captions).
- **Comprehend vs Translate:** Comprehend understands text (sentiment, entities); it does not
  translate.
- **Comprehend Medical vs Macie:** PHI in clinical free text → Comprehend Medical. Macie
  discovers sensitive data in S3 buckets for security posture.
- **Lex vs Connect:** Lex is the bot; Connect is the contact center that can use the bot.
- **SageMaker AI is for custom models.** If a pre-trained AI service already does the job
  (sentiment, OCR, translation), the managed AI service is less effort than SageMaker AI.
- **Single-instance SageMaker endpoints are not highly available.**
- **Polly lexicons vs SSML:** lexicons fix how specific words are pronounced everywhere; SSML
  controls style within a request (whisper, pauses, emphasis).
- **Personalize is out of scope**, so if it appears it is probably a distractor.

## Key takeaways

- Rekognition: images/video, labels, faces, celebrities, text in images, content moderation with
  confidence thresholds.
- Transcribe: speech to text, PII redaction, automatic language identification, Call Analytics.
- Polly: text to speech; lexicons for pronunciation; SSML for style.
- Translate: language translation; custom terminology for brand terms.
- Lex: chatbots and voice bots (intents, slots, Lambda fulfillment). Connect: contact center.
- Comprehend: NLP for sentiment, entities, key phrases, language, custom classification.
- Comprehend Medical: clinical text, DetectPHI.
- Textract: text, handwriting, forms, tables, invoices, IDs from documents.
- SageMaker AI: build, train, deploy custom models; real-time, serverless, async, batch inference.
- HA for SageMaker AI endpoints: 2+ instances across AZs plus auto scaling.
- Decouple AI calls with S3 events, SQS, SNS and Step Functions; async APIs notify through SNS.
- Kendra (maintenance) and Personalize (out of scope) are distractors.

## Further reading

- Amazon Rekognition: https://docs.aws.amazon.com/rekognition/latest/dg/what-is.html
- Rekognition content moderation: https://docs.aws.amazon.com/rekognition/latest/dg/moderation.html
- Amazon Transcribe: https://docs.aws.amazon.com/transcribe/latest/dg/what-is.html
- Amazon Polly: https://docs.aws.amazon.com/polly/latest/dg/what-is.html
- Amazon Translate: https://docs.aws.amazon.com/translate/latest/dg/what-is.html
- Amazon Lex V2: https://docs.aws.amazon.com/lexv2/latest/dg/what-is.html
- Amazon Comprehend: https://docs.aws.amazon.com/comprehend/latest/dg/what-is.html
- Amazon Comprehend Medical: https://docs.aws.amazon.com/comprehend-medical/latest/dev/comprehendmedical-welcome.html
- Amazon SageMaker AI: https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html
- SageMaker AI inference options: https://docs.aws.amazon.com/sagemaker/latest/dg/deploy-model.html
- Amazon Textract: https://docs.aws.amazon.com/textract/latest/dg/what-is.html
- Comprehend availability change: https://docs.aws.amazon.com/comprehend/latest/dg/comprehend-availability-change.html
