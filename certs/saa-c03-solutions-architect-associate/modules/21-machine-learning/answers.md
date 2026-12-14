# Answers: Machine Learning Services

SAA-C03 · Module 21 · questions in [questions.md](questions.md)

---

### Q1
**Answer:** B

**Why B:** Rekognition's DetectLabels API returns objects, scenes and concepts in an image with confidence scores, using pre-trained models, so no ML expertise is needed.

**Why not the others:**
- A: Textract extracts text and structured data from documents, not scene labels from photos.
- C: Comprehend analyzes text, not images.
- D: A custom model is unnecessary effort when a pre-trained service already does labeling.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/labels.html

---

### Q2
**Answer:** D

**Why D:** An S3 event invokes Lambda on each upload, Lambda calls Rekognition DetectModerationLabels to detect explicit or violent content, and only images that pass are published. It is serverless, event-driven and uses a pre-trained model.

**Why not the others:**
- A: Comprehend analyzes text, not images, and an hourly EC2 poller is neither serverless nor immediate.
- B: Macie discovers sensitive data such as PII in S3; it does not moderate image content.
- C: Textract reads text in documents; it does not detect explicit imagery.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/moderation.html

---

### Q3
**Answer:** A

**Why A:** Moderation labels come with confidence scores. Raising the minimum confidence threshold means only labels Rekognition is more certain about flag an image, which reduces false positives sent to reviewers.

**Why not the others:**
- B: Comprehend does not analyze images.
- C: Lowering the threshold flags even more harmless images.
- D: Grayscale conversion does not address the threshold and can hurt accuracy.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/moderation.html

---

### Q4
**Answer:** C

**Why C:** Amazon Transcribe uses automatic speech recognition to convert audio files in S3 into text transcripts.

**Why not the others:**
- A: Polly does the opposite, converting text to speech.
- B: Translate converts text between languages; it does not process audio.
- D: Lex builds conversational bots; it is not a batch transcription service for recordings.

**Ref:** https://docs.aws.amazon.com/transcribe/latest/dg/what-is.html

---

### Q5
**Answer:** B

**Why B:** Transcribe can automatically identify and redact PII such as card numbers and Social Security numbers in the transcript it produces. It is a job setting, so no code is required.

**Why not the others:**
- A: Macie can find PII in S3 after the fact, but deleting the whole transcript loses the data and the PII was already stored.
- C: Custom regular expressions are development effort and miss variations.
- D: Encryption protects data at rest but the PII is still in the transcript for anyone who can read it.

**Ref:** https://docs.aws.amazon.com/transcribe/latest/dg/pii-redaction.html

---

### Q6
**Answer:** D

**Why D:** Automatic language identification detects the dominant language of each file, and multi-language identification handles audio that switches between languages, with no manual language selection.

**Why not the others:**
- A: Custom vocabularies improve recognition of specific terms; they do not identify languages.
- B: Diarization separates speakers, not languages.
- C: Translate converts text after transcription; it does not help Transcribe recognize the source language.

**Ref:** https://docs.aws.amazon.com/transcribe/latest/dg/lang-id.html

---

### Q7
**Answer:** A

**Why A:** Amazon Polly turns text into lifelike speech in many voices and languages, ideal for narration.

**Why not the others:**
- B: Transcribe converts speech to text.
- C: Lex builds chatbots; it is not a narration tool.
- D: Rekognition analyzes images and video.

**Ref:** https://docs.aws.amazon.com/polly/latest/dg/what-is.html

---

### Q8
**Answer:** C

**Why C:** Polly pronunciation lexicons define how specific words, stylized names and acronyms are spoken. Once uploaded and referenced in SynthesizeSpeech, they apply to every request without editing scripts.

**Why not the others:**
- A: Transcribe custom vocabularies help speech-to-text recognition, not speech output.
- B: Translate terminology affects translation, not pronunciation.
- D: Changing voices does not change how a word is pronounced.

**Ref:** https://docs.aws.amazon.com/polly/latest/dg/managing-lexicons.html

---

### Q9
**Answer:** B

**Why B:** SSML tags control how Polly speaks within a request: whispering, pauses (break), emphasis, phonetic pronunciation, and the newscaster speaking style.

**Why not the others:**
- A: Lexicons define pronunciation of specific words, not whispering, pauses or style.
- C: Transcribe converts speech to text and cannot change generated audio.
- D: Lex is for conversational bots, not speech styling.

**Ref:** https://docs.aws.amazon.com/polly/latest/dg/ssml.html

---

### Q10
**Answer:** D

**Why D:** Amazon Translate provides neural machine translation in real time (TranslateText) or in batch, which suits localizing product content in many languages.

**Why not the others:**
- A: Comprehend can detect the language and sentiment but does not translate.
- B: Polly produces speech, not translated text.
- C: Textract extracts text from documents; it does not translate.

**Ref:** https://docs.aws.amazon.com/translate/latest/dg/what-is.html

---

### Q11
**Answer:** A

**Why A:** Lex understands text and voice input, recognizes intents, prompts for missing slot values (size, address), and invokes a Lambda function to fulfill the order against the backend.

**Why not the others:**
- B: Polly only speaks text; SQS does not provide natural language understanding.
- C: Custom classification labels text but does not run a multi-turn conversation.
- D: Transcribe converts speech to text but does not manage intents or dialog.

**Ref:** https://docs.aws.amazon.com/lexv2/latest/dg/what-is.html

---

### Q12
**Answer:** C

**Why C:** Amazon Connect is a cloud contact center with no telephony hardware to manage, and its contact flows can hand callers to an Amazon Lex bot and then transfer them to human agents.

**Why not the others:**
- A: Building a voice platform on EC2 means managing telephony and servers.
- B: SMS and queues do not provide voice calls or a contact center.
- D: A WebSocket API is not a phone contact center, and Comprehend does not run voice conversations.

**Ref:** https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html

---

### Q13
**Answer:** B

**Why B:** Comprehend sentiment analysis classifies text as positive, negative, neutral or mixed, with no model to train.

**Why not the others:**
- A: Rekognition analyzes images and video.
- C: Translate changes language but does not judge sentiment.
- D: Lex builds chatbots; it does not analyze email sentiment.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-sentiment.html

---

### Q14
**Answer:** D

**Why D:** Comprehend entity detection identifies organizations, people, locations, dates and other entities in text using pre-trained models, fully managed.

**Why not the others:**
- A: Textract FORMS extracts key-value pairs from scanned documents, not entities from article text.
- B: DetectText reads text in images; it does not classify entities.
- C: A custom model requires training, which the requirement excludes.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-entities.html

---

### Q15
**Answer:** A

**Why A:** Comprehend Medical extracts medical entities (conditions, medications, dosages) from unstructured clinical text and its DetectPHI operation identifies protected health information.

**Why not the others:**
- B: Macie discovers sensitive data in S3 objects for security; it does not extract medical entities.
- C: Translate changes language only.
- D: Rekognition analyzes images.

**Ref:** https://docs.aws.amazon.com/comprehend-medical/latest/dev/comprehendmedical-welcome.html

---

### Q16
**Answer:** C

**Why C:** Textract extracts printed text and handwriting and understands document structure such as forms and tables; AnalyzeExpense is purpose-built for invoices and receipts.

**Why not the others:**
- A: DetectLabels identifies objects and scenes, not document fields.
- B: Comprehend works on plain text and cannot read scanned PDFs or tables.
- D: Transcribe works on audio.

**Ref:** https://docs.aws.amazon.com/textract/latest/dg/invoices-receipts.html

---

### Q17
**Answer:** B

**Why B:** Textract AnalyzeID extracts standard fields such as name, date of birth, document number and expiration date from passports and driver's licenses, with no training.

**Why not the others:**
- A: CompareFaces matches faces, not text fields.
- C: Comprehend works on text, not images of ID documents, and needs training.
- D: A custom OCR model is far more effort.

**Ref:** https://docs.aws.amazon.com/textract/latest/dg/how-it-works-identity.html

---

### Q18
**Answer:** D

**Why D:** SageMaker AI provides a fully managed environment to prepare data, build, train, tune and deploy custom models such as a churn predictor trained on the company's own labeled data.

**Why not the others:**
- A: Comprehend is NLP on text, not tabular churn prediction.
- B: Personalize produces recommendations and is out of scope for this exam; it does not build churn classifiers.
- C: Rekognition Custom Labels trains image models only.

**Ref:** https://docs.aws.amazon.com/sagemaker/latest/dg/whatis.html

---

### Q19
**Answer:** A, B

**Why A, B:** With two or more instances, SageMaker AI distributes them across Availability Zones, so one instance or AZ failure does not take down the endpoint. Auto scaling on a metric such as InvocationsPerInstance adds instances during spikes and removes them afterward.

**Why not the others:**
- C: A bigger single instance is still a single point of failure.
- D: Batch Transform is offline scoring and cannot serve real-time fraud checks.
- E: Endpoint instances are managed; snapshots do not provide availability.

**Ref:** https://docs.aws.amazon.com/sagemaker/latest/dg/best-practices.html

---

### Q20
**Answer:** C

**Why C:** Serverless Inference scales compute with request volume and down to zero, billing only for processing time. It suits intermittent, unpredictable traffic that can tolerate cold starts.

**Why not the others:**
- A: Two always-on instances bill even when there are no requests.
- B: Batch Transform is for offline datasets and is not an interactive endpoint.
- D: A GPU instance running constantly is the most expensive option for idle periods.

**Ref:** https://docs.aws.amazon.com/sagemaker/latest/dg/serverless-endpoints.html

---

### Q21
**Answer:** B

**Why B:** Batch Transform runs inference over an entire dataset in S3, writes results back to S3, and shuts down the compute when done, with no persistent endpoint.

**Why not the others:**
- A: Fifty million individual endpoint calls are slow and require an always-on endpoint.
- C: Serverless Inference is for intermittent online requests, not bulk offline scoring.
- D: Comprehend does not run the company's trained SageMaker AI model.

**Ref:** https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform.html

---

### Q22
**Answer:** D

**Why D:** Asynchronous Inference queues incoming requests, supports payloads up to 1 GB and processing times up to one hour, writes results to S3 with optional SNS notifications, and can scale the instance count to zero when there are no requests.

**Why not the others:**
- A: Real-time endpoints have much smaller payload limits and short timeouts, and they do not scale to zero.
- B: Serverless Inference has small payload limits and short timeouts.
- C: Batch Transform processes datasets as scheduled jobs rather than accepting individual requests as they arrive.

**Ref:** https://docs.aws.amazon.com/sagemaker/latest/dg/async-inference.html

---

### Q23
**Answer:** B, E

**Why B, E:** StartDocumentAnalysis processes multipage PDFs asynchronously and publishes completion to an SNS topic, so the starting Lambda returns immediately. An SQS queue subscribed to the topic buffers completions during spikes, and a consumer Lambda fetches results and writes them to DynamoDB. Each stage is decoupled.

**Why not the others:**
- A: The synchronous API does not process multipage PDFs, and waiting in Lambda is what the design must avoid.
- C: Polling from EC2 wastes resources and adds servers to manage.
- D: Textract reads documents from S3 (or bytes in the request), not from EFS.

**Ref:** https://docs.aws.amazon.com/textract/latest/dg/api-async.html

---

### Q24
**Answer:** A

**Why A:** Step Functions orchestrates the steps with built-in service integrations for Transcribe and Comprehend, configurable retries, and a visual execution history, with minimal custom code.

**Why not the others:**
- B: A single Lambda that sleeps while waiting wastes runtime, can hit its timeout on long audio, and has no per-step retry or visual tracking.
- C: An EC2 cron job is servers and scripts to maintain.
- D: Comprehend analyzes text, not raw audio from a stream.

**Ref:** https://docs.aws.amazon.com/step-functions/latest/dg/supported-services-awssdk.html

---

### Q25
**Answer:** C, D

**Why C, D:** Transcribe produces English subtitles (it can output SRT/WebVTT caption files) from the audio, and Translate converts them into Spanish and Japanese.

**Why not the others:**
- A: Polly creates speech, not subtitles.
- B: Rekognition text detection reads on-screen text, not spoken words.
- E: The source language is already known to be English.

**Ref:** https://docs.aws.amazon.com/transcribe/latest/dg/subtitles.html

---

### Q26
**Answer:** A

**Why A:** Rekognition CompareFaces compares a face in a source image with faces in a target image and returns a similarity score, which is the standard identity-verification step.

**Why not the others:**
- B: AnalyzeID extracts text fields from ID documents; it does not compare faces with a selfie.
- C: Training a custom model is unnecessary effort.
- D: Comprehend works only on text.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/faces-comparefaces.html

---

### Q27
**Answer:** C

**Why C:** Indexing faces into a Rekognition collection stores face vectors, and SearchFacesByImage finds matches for a new face across the whole collection in one call.

**Why not the others:**
- A: DetectLabels identifies objects, not individual identities.
- B: Twenty thousand CompareFaces calls per camera image is slow and costly.
- D: Celebrity recognition only identifies public figures, not employees.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/collections.html

---

### Q28
**Answer:** B

**Why B:** Rekognition celebrity recognition identifies well-known people in images and video.

**Why not the others:**
- A: Custom Labels trains on your own labeled images, which is not needed for well-known people.
- C: PPE detection checks for safety equipment such as helmets and masks.
- D: Text detection reads text in images.

**Ref:** https://docs.aws.amazon.com/rekognition/latest/dg/celebrities.html

---

### Q29
**Answer:** D

**Why D:** Transcribe converts the spoken audio into text with word-level timestamps, and indexing those transcripts in OpenSearch makes them searchable and links results to positions in the video.

**Why not the others:**
- A: Label detection identifies visual objects, not spoken words.
- B: Polly produces speech; it does not index existing audio.
- C: Textract reads documents and would only capture on-screen text, not speech.

**Ref:** https://docs.aws.amazon.com/transcribe/latest/dg/how-input.html

---

### Q30
**Answer:** A

**Why A:** Lex, Lambda and DynamoDB are Regional managed services that run across multiple AZs by default, so the design already tolerates an AZ failure without extra operational work.

**Why not the others:**
- B: A single EC2 instance in one AZ introduces a single point of failure.
- C: Memcached is a non-durable cache with no replication and is less available than DynamoDB.
- D: Manual switching between bots adds work and does not address the backend.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/security-resilience.html

---

### Q31
**Answer:** C

**Why C:** Amazon Translate custom terminology defines how specific terms such as product names are translated (or kept unchanged), and it is applied to translation requests.

**Why not the others:**
- A: Detecting names does not change how Translate translates them.
- B: Manual translation removes the benefit of automation.
- D: Polly lexicons control pronunciation in speech, not translation.

**Ref:** https://docs.aws.amazon.com/translate/latest/dg/how-custom-terminology.html

---

### Q32
**Answer:** A, C

**Why A, C:** Polly is text to speech. Textract extracts text, forms and tables from scanned documents.

**Why not the others:**
- B: Transcribe is speech to text.
- D: Comprehend analyzes text; Rekognition detects objects in images.
- E: Translate translates text; Rekognition analyzes images and video.

**Ref:** https://docs.aws.amazon.com/textract/latest/dg/what-is.html

---

### Q33
**Answer:** A, C, E

**Why A, C, E:** Translate normalizes reviews into English for a single-language report. Comprehend detects sentiment per review (it also supports several languages directly). Writing results to S3 lets analysts query them with Athena, all serverless.

**Why not the others:**
- B: Audio is not needed for a sentiment report.
- D: The reviews are already text; Textract is for scanned documents.
- F: Images are not part of the requirement.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-sentiment.html

---

### Q34
**Answer:** B

**Why B:** An SQS queue buffers spikes, Lambda's maximum concurrency on the event source (or reserved concurrency) keeps the call rate within the Rekognition TPS quota, failed messages are retried, and a dead-letter queue captures any that still fail, so no image is lost.

**Why not the others:**
- A: More memory makes each call faster, which can increase the rate and worsen throttling.
- C: Calling from the app spreads the problem to clients and exposes credentials or requires extra auth; it does not respect quotas.
- D: Textract reads documents; it does not analyze photos.

**Ref:** https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html

---

### Q35
**Answer:** D

**Why D:** Comprehend custom classification trains a classifier on labeled example documents and then assigns categories to new text, without the company managing an ML platform.

**Why not the others:**
- A: Sentiment tells how the customer feels, not which team should handle the ticket.
- B: Lex intents are for interactive bots, not batch ticket routing.
- C: Custom terminology is for translation.

**Ref:** https://docs.aws.amazon.com/comprehend/latest/dg/how-document-classification.html

---

### Q36
**Answer:** C

**Why C:** Transcribe Call Analytics is purpose-built for contact center audio: it transcribes and returns sentiment per speaker, talk time, interruptions, non-talk time, and detected issues, with no custom code.

**Why not the others:**
- A: Polly generates speech; it does not analyze calls.
- B: Lex logs only cover bot conversations, not recorded agent calls.
- D: Rekognition Video analyzes visuals, not audio.

**Ref:** https://docs.aws.amazon.com/transcribe/latest/dg/call-analytics.html

---

### Q37
**Answer:** A

**Why A:** StartSpeechSynthesisTask synthesizes long text asynchronously, writes the audio file to S3, and can publish a completion notification to an SNS topic.

**Why not the others:**
- B: Synchronous SynthesizeSpeech has a much smaller text limit per request and API Gateway has a short integration timeout.
- C: Transcribe converts speech to text, the reverse.
- D: Translate does not produce audio.

**Ref:** https://docs.aws.amazon.com/polly/latest/dg/asynchronous.html

---

### Q38
**Answer:** B

**Why B:** Managed Spot Training uses spare EC2 capacity for training jobs, saving up to 90% compared with On-Demand. Checkpoints in S3 let interrupted jobs resume.

**Why not the others:**
- A: A 3-year commitment does not fit bursty training jobs and saves less than Spot.
- C: Serverless Inference is for hosting predictions, not training.
- D: A larger On-Demand instance costs more.

**Ref:** https://docs.aws.amazon.com/sagemaker/latest/dg/model-managed-spot-training.html

---
