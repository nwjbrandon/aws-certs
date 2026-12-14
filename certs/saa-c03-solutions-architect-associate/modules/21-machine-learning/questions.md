# Questions: Machine Learning Services

SAA-C03 · Module 21 · 38 questions · answers in [answers.md](answers.md)

---

### Q1
**Task:** 3.5 · **Difficulty:** easy

A stock photography website wants to tag each uploaded photo automatically with the objects and scenes it contains (for example "beach", "dog", "sunset") so that users can search by keyword. The company has no ML expertise. Which AWS service should it use?

- A. Amazon Textract
- B. Amazon Rekognition
- C. Amazon Comprehend
- D. Amazon SageMaker AI with a custom model trained from scratch

---

### Q2
**Task:** 2.1 · **Difficulty:** medium

A social media app lets users upload profile images to Amazon S3. Images that contain explicit or violent content must be blocked before they become publicly visible. The company wants a serverless, event-driven solution with no ML model to build. Which solution meets these requirements?

- A. Run an EC2 instance that lists the bucket every hour and uses Amazon Comprehend to analyze each image
- B. Use Amazon Macie to scan the bucket for sensitive images
- C. Use Amazon Textract to detect inappropriate text in each image
- D. Configure an S3 event notification that invokes an AWS Lambda function, which calls Amazon Rekognition DetectModerationLabels and publishes only images that pass

---

### Q3
**Task:** 3.5 · **Difficulty:** medium

A video-sharing platform uses Amazon Rekognition content moderation. Too many harmless images are being flagged as unsafe and sent to the manual review queue, overwhelming the reviewers. What should a solutions architect change FIRST?

- A. Raise the minimum confidence threshold used when deciding whether a moderation label flags an image
- B. Switch the moderation calls to Amazon Comprehend
- C. Lower the minimum confidence threshold to 10%
- D. Convert the images to grayscale before analysis

---

### Q4
**Task:** 3.5 · **Difficulty:** easy

A bank records all customer service phone calls as audio files in Amazon S3. Compliance analysts want written transcripts of each call so they can search them. Which service converts the recordings to text?

- A. Amazon Polly
- B. Amazon Translate
- C. Amazon Transcribe
- D. Amazon Lex

---

### Q5
**Task:** 3.5 · **Difficulty:** medium

An insurance company transcribes recorded claim calls with Amazon Transcribe. Callers often read out credit card numbers and Social Security numbers, and the transcripts stored in Amazon S3 must not contain this information. Which solution requires the LEAST development effort?

- A. Run Amazon Macie on the transcript bucket and delete flagged files
- B. Enable PII redaction in the Amazon Transcribe jobs
- C. Write a Lambda function with regular expressions to mask numbers in each transcript
- D. Encrypt the transcripts with AWS KMS

---

### Q6
**Task:** 3.5 · **Difficulty:** medium

A global travel agency receives voicemail recordings in many languages, and the language of each recording is not known in advance. Some recordings switch between two languages. The agency wants accurate transcripts without manually selecting a language per file. Which Amazon Transcribe capability should it use?

- A. Custom vocabularies
- B. Speaker diarization
- C. Amazon Translate integration
- D. Automatic language identification, including multi-language identification

---

### Q7
**Task:** 3.5 · **Difficulty:** easy

An e-learning company wants to turn written lesson scripts into natural-sounding audio narration in several voices, without hiring voice actors. Which AWS service should it use?

- A. Amazon Polly
- B. Amazon Transcribe
- C. Amazon Lex
- D. Amazon Rekognition

---

### Q8
**Task:** 3.5 · **Difficulty:** medium

A company uses Amazon Polly to read product announcements aloud. Polly pronounces the company's stylized brand name "Kl0udN1ne" letter by letter and reads the acronym "SLA" as a word. The company wants every request to pronounce these terms correctly without editing each script. What should it do?

- A. Switch to Amazon Transcribe custom vocabularies
- B. Translate the scripts with Amazon Translate custom terminology first
- C. Upload a pronunciation lexicon to Amazon Polly and reference it in the SynthesizeSpeech requests
- D. Use a different Polly voice for each term

---

### Q9
**Task:** 3.5 · **Difficulty:** medium

A podcast production team generates audio with Amazon Polly. For certain segments they want the voice to whisper, pause for two seconds, and emphasize specific words, and for news segments they want a newscaster style. How should they achieve this?

- A. Use pronunciation lexicons for each segment
- B. Mark up the input text with Speech Synthesis Markup Language (SSML) tags
- C. Post-process the audio with Amazon Transcribe
- D. Use Amazon Lex to control the speaking style

---

### Q10
**Task:** 3.5 · **Difficulty:** easy

An online retailer wants to display its product descriptions and customer reviews in 12 languages and translate new content automatically as it is published. Which service should it use?

- A. Amazon Comprehend
- B. Amazon Polly
- C. Amazon Textract
- D. Amazon Translate

---

### Q11
**Task:** 2.1 · **Difficulty:** medium

A pizza chain wants customers to order through a chatbot in its mobile app by typing or speaking ("I'd like a large pepperoni for delivery"). The bot must understand the customer's intent, ask for missing details such as size and address, and then call a backend to place the order. Which service should be used to build the bot?

- A. Amazon Lex with an AWS Lambda function for fulfillment
- B. Amazon Polly with an Amazon SQS queue
- C. Amazon Comprehend custom classification
- D. Amazon Transcribe streaming with Amazon SNS

---

### Q12
**Task:** 2.1 · **Difficulty:** medium

A utility company wants to replace its on-premises call center hardware with a cloud contact center. Callers should first talk to a voice bot that can answer outage questions and take meter readings, and be transferred to a human agent when needed. The company wants to avoid managing telephony infrastructure. Which combination meets these requirements?

- A. Amazon Polly and Amazon Transcribe running on EC2 behind a Network Load Balancer
- B. Amazon SNS SMS messages and Amazon SQS
- C. Amazon Connect with an Amazon Lex bot in the contact flow
- D. Amazon API Gateway WebSocket API with Amazon Comprehend

---

### Q13
**Task:** 3.5 · **Difficulty:** easy

A hotel group receives thousands of guest feedback emails each day. Management wants each email classified as positive, negative, neutral or mixed, so negative feedback can be escalated. Which service should be used?

- A. Amazon Rekognition
- B. Amazon Comprehend
- C. Amazon Translate
- D. Amazon Lex

---

### Q14
**Task:** 3.5 · **Difficulty:** medium

A financial news aggregator wants to automatically extract the names of companies, people, locations and dates mentioned in each article and store them as searchable tags. The solution must be fully managed with no model training. Which solution meets these requirements?

- A. Amazon Textract AnalyzeDocument with the FORMS feature
- B. Amazon Rekognition DetectText
- C. Amazon SageMaker AI with a custom named-entity model
- D. Amazon Comprehend entity detection

---

### Q15
**Task:** 3.5 · **Difficulty:** medium

A hospital wants to analyze unstructured physician notes and discharge summaries to extract medical conditions, medications and dosages, and to identify protected health information (PHI) before the notes are shared with researchers. Which service should it use?

- A. Amazon Comprehend Medical
- B. Amazon Macie
- C. Amazon Translate
- D. Amazon Rekognition

---

### Q16
**Task:** 3.5 · **Difficulty:** medium

An accounts-payable team receives scanned supplier invoices as PDFs. It needs to extract vendor names, invoice totals, line-item tables and handwritten notes into structured data for its ERP system, without building ML models. Which service should it use?

- A. Amazon Rekognition DetectLabels
- B. Amazon Comprehend key phrase extraction
- C. Amazon Textract
- D. Amazon Transcribe

---

### Q17
**Task:** 3.5 · **Difficulty:** medium

A car rental company wants customers to photograph their passport or driver's license during online check-in. The application must extract fields such as name, date of birth, document number and expiration date automatically. Which solution requires the LEAST development effort?

- A. Amazon Rekognition CompareFaces
- B. Amazon Textract AnalyzeID
- C. Amazon Comprehend custom entity recognition trained on ID images
- D. Amazon SageMaker AI with a custom OCR model

---

### Q18
**Task:** 3.5 · **Difficulty:** medium

A telecom company has five years of labeled customer data and wants to build, train and deploy a custom model that predicts which customers are likely to cancel their contracts next month. It wants a fully managed environment that covers the whole ML lifecycle. Which service should it use?

- A. Amazon Comprehend
- B. Amazon Personalize
- C. Amazon Rekognition Custom Labels
- D. Amazon SageMaker AI

---

### Q19
**Task:** 2.2 · **Difficulty:** hard

A fraud detection model is hosted on an Amazon SageMaker AI real-time endpoint backed by a single ml.c5.xlarge instance. Last month an instance failure caused a 15-minute outage, and traffic spikes during holidays cause latency to increase. Which combination of actions will improve availability and handle spikes? (Choose two.)

- A. Configure the endpoint with at least two instances so SageMaker AI places them in different Availability Zones
- B. Configure auto scaling for the endpoint variant based on a metric such as InvocationsPerInstance
- C. Replace the instance with one larger instance type
- D. Switch to SageMaker AI Batch Transform
- E. Take hourly EBS snapshots of the endpoint instance

---

### Q20
**Task:** 2.2 · **Difficulty:** medium

A startup hosts an image-classification model that receives a few hundred requests on some days and none on others, with no predictable pattern. A response within a few seconds is acceptable, including occasional cold starts. The startup wants to stop paying for idle instances. Which SageMaker AI inference option is MOST cost-effective?

- A. Real-time endpoint with two instances
- B. Batch Transform job run every minute
- C. Serverless Inference
- D. Real-time endpoint with a multi-model configuration on a GPU instance

---

### Q21
**Task:** 3.5 · **Difficulty:** medium

A retailer needs to score its 50 million customer records once a night with a trained SageMaker AI model to produce next-day marketing segments. The input and output datasets are in Amazon S3, and no one needs real-time predictions. Which inference option is the BEST fit?

- A. A real-time endpoint called by a Lambda function for each record
- B. SageMaker AI Batch Transform
- C. SageMaker AI Serverless Inference
- D. Amazon Comprehend custom classification

---

### Q22
**Task:** 2.1 · **Difficulty:** medium

A medical imaging company runs a model that analyzes 600 MB image files and takes up to 20 minutes per request. Requests arrive in bursts and can be queued. The company wants requests to be accepted immediately, processed when capacity is available, and the instances to scale down to zero when idle. Which SageMaker AI inference option should it use?

- A. Real-time endpoint
- B. Serverless Inference
- C. Batch Transform
- D. Asynchronous Inference

---

### Q23
**Task:** 2.1 · **Difficulty:** hard

A tax-preparation company receives multipage PDF returns into an S3 bucket. Each document must be analyzed with Amazon Textract, and the extracted data stored in DynamoDB. Uploads spike at the filing deadline. The design must be loosely coupled and must not keep Lambda functions waiting for Textract jobs to finish. Which combination of steps meets these requirements? (Choose two.)

- A. Call the synchronous AnalyzeDocument API from Lambda and wait for the result for each multipage PDF
- B. Use an S3 event to invoke a Lambda function that calls StartDocumentAnalysis with an SNS topic as the notification channel
- C. Poll GetDocumentAnalysis every second from an EC2 instance for each job
- D. Store the PDFs in Amazon EFS so Textract can read them directly
- E. Subscribe an SQS queue to the SNS topic and have a Lambda function consume the queue, call GetDocumentAnalysis, and write the results to DynamoDB

---

### Q24
**Task:** 2.1 · **Difficulty:** medium

A media company wants a workflow that, for each recorded interview uploaded to S3, transcribes the audio, analyzes the transcript's sentiment and key phrases, and stores the results. Each step must retry on failure, and operators want a visual view of each execution's progress. Which solution meets these requirements with the LEAST custom code?

- A. An AWS Step Functions state machine that calls Amazon Transcribe and Amazon Comprehend through service integrations
- B. A single Lambda function that calls both services in sequence and sleeps while waiting
- C. A cron job on EC2 that runs a shell script for each file
- D. An Amazon Kinesis Data Stream that sends audio to Comprehend

---

### Q25
**Task:** 3.5 · **Difficulty:** hard

A training company publishes English-language video courses and wants to add Spanish and Japanese subtitles automatically to each new video. Which combination of services should a solutions architect use? (Choose two.)

- A. Amazon Polly to read the subtitles aloud
- B. Amazon Rekognition to detect text in the video frames
- C. Amazon Transcribe to generate English subtitles from the audio
- D. Amazon Translate to translate the subtitles into Spanish and Japanese
- E. Amazon Comprehend to detect the dominant language

---

### Q26
**Task:** 3.5 · **Difficulty:** medium

A fintech app requires new users to upload a photo of their ID card and a selfie during onboarding. The app must confirm that the face in the selfie matches the face on the ID. Which solution requires the LEAST effort?

- A. Use Amazon Rekognition CompareFaces on the two images
- B. Use Amazon Textract AnalyzeID on the selfie
- C. Train a face-matching model with SageMaker AI
- D. Use Amazon Comprehend to compare the two images

---

### Q27
**Task:** 3.5 · **Difficulty:** medium

A building security team maintains photos of authorized employees. When a camera captures a face at a door, the system must find whether it matches any of 20,000 stored employee faces. Which Amazon Rekognition approach meets this requirement?

- A. Call DetectLabels on each camera image
- B. Call CompareFaces against each of the 20,000 photos in turn
- C. Index employee faces into a Rekognition face collection and call SearchFacesByImage
- D. Use RecognizeCelebrities with the employee photos

---

### Q28
**Task:** 3.5 · **Difficulty:** easy

A broadcaster wants to automatically identify well-known public figures appearing in its archive of news photos to build a searchable index. Which Amazon Rekognition feature should it use?

- A. Custom Labels
- B. Celebrity recognition
- C. PPE detection
- D. Text detection

---

### Q29
**Task:** 3.5 · **Difficulty:** medium

A broadcaster wants staff to search 10,000 hours of archived video by the words spoken in it, for example to find every clip where a guest says "interest rates". Which solution meets this requirement?

- A. Use Amazon Rekognition label detection on the videos
- B. Use Amazon Polly to generate audio indexes
- C. Use Amazon Textract on extracted video frames
- D. Use Amazon Transcribe to create transcripts with timestamps and index them in Amazon OpenSearch Service

---

### Q30
**Task:** 2.2 · **Difficulty:** hard

A bank's Amazon Lex bot lets customers check their balance. The bot calls an AWS Lambda function for fulfillment, which reads balances from a DynamoDB table. The bank wants the backend to remain available if an Availability Zone fails, with the least operational effort. Which design meets this requirement?

- A. Keep Lex with Lambda fulfillment and DynamoDB, because Lambda and DynamoDB run across multiple Availability Zones in the Region by default
- B. Replace Lambda with a single EC2 instance in one Availability Zone
- C. Copy the DynamoDB table to an ElastiCache (Memcached) node and read from it
- D. Deploy two Lex bots and switch between them manually during an outage

---

### Q31
**Task:** 3.5 · **Difficulty:** medium

A software company uses Amazon Translate to localize its documentation. Product names such as "CloudPilot" and certain technical terms are being translated literally, which confuses customers. What should the company do?

- A. Use Amazon Comprehend to detect the product names before translation
- B. Translate the documents manually
- C. Create an Amazon Translate custom terminology file and apply it to translation requests
- D. Use Amazon Polly lexicons for the product names

---

### Q32
**Task:** 3.5 · **Difficulty:** easy

Which pairings of service and capability are correct? (Choose two.)

- A. Amazon Polly – converts text into lifelike speech
- B. Amazon Transcribe – converts text into speech
- C. Amazon Textract – extracts text, forms and tables from scanned documents
- D. Amazon Comprehend – detects objects in images
- E. Amazon Rekognition – translates text between languages

---

### Q33
**Task:** 3.5 · **Difficulty:** hard

An international marketplace collects product reviews in 15 languages and stores them in Amazon S3. The business wants a monthly report of sentiment per product, in a single language, that analysts can query with SQL without managing servers. Which services should be part of the solution? (Choose three.)

- A. Amazon Translate to convert reviews into English where needed
- B. Amazon Polly to convert the reviews to audio
- C. Amazon Comprehend to detect sentiment for each review
- D. Amazon Textract to extract text from the reviews
- E. Amazon Athena to query the sentiment results stored in S3
- F. Amazon Rekognition to analyze review images

---

### Q34
**Task:** 2.1 · **Difficulty:** medium

A photo-sharing app uses S3 event notifications to invoke a Lambda function that calls Amazon Rekognition for each upload. During a marketing campaign, uploads spike to many times normal volume, and Rekognition returns throttling errors because the account's transactions-per-second quota is exceeded. Some images are never processed. What is the MOST resilient fix?

- A. Increase the Lambda function's memory to 10 GB
- B. Send the S3 events to an Amazon SQS queue, have Lambda consume the queue with limited concurrency, and configure a dead-letter queue
- C. Call Rekognition from the mobile app directly
- D. Replace Rekognition with Amazon Textract

---

### Q35
**Task:** 3.5 · **Difficulty:** medium

A help desk receives 20,000 support tickets per day. The company has 50,000 historical tickets labeled with the correct team (billing, technical, account, shipping). It wants new tickets routed to the right team automatically, using a managed NLP service rather than building its own ML platform. Which solution meets these requirements?

- A. Amazon Comprehend sentiment analysis
- B. Amazon Lex intents
- C. Amazon Translate custom terminology
- D. Amazon Comprehend custom classification trained on the labeled tickets

---

### Q36
**Task:** 3.5 · **Difficulty:** medium

A contact center wants to analyze recorded customer calls to measure customer and agent sentiment, talk time, interruptions and the main issues raised, with the least development effort. Which solution meets these requirements?

- A. Amazon Polly with SSML
- B. Amazon Lex conversation logs
- C. Amazon Transcribe Call Analytics
- D. Amazon Rekognition Video

---

### Q37
**Task:** 2.1 · **Difficulty:** medium

A publishing company wants to convert full-length articles (tens of thousands of characters each) into MP3 audio files stored in Amazon S3, and be notified when each file is ready. Which approach meets these requirements?

- A. Use the Amazon Polly StartSpeechSynthesisTask API with an S3 output location and an SNS topic
- B. Call SynthesizeSpeech synchronously for the whole article from API Gateway
- C. Use Amazon Transcribe batch jobs
- D. Use Amazon Translate batch translation jobs

---

### Q38
**Task:** 3.5 · **Difficulty:** medium

A data science team trains large models on Amazon SageMaker AI. Training jobs can be interrupted and resumed from checkpoints, and the team wants to reduce training costs significantly. What should a solutions architect recommend?

- A. Run training on Reserved Instances purchased for 3 years
- B. Use SageMaker AI Managed Spot Training with checkpointing to Amazon S3
- C. Use Serverless Inference for training
- D. Run training on a single larger On-Demand instance

---
