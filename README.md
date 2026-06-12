# LLM Projects

This section highlights LLM projects I have worked on and continue working on, learning from ed donner llm engineering course, covering API-based LLM usage, local model usage, tool calling, memory, multi-agent conversations, and audio transcription.

## 1st Project: Simple Question-and-Answer Tool

This project is a basic question-and-answer application that allows a user to ask a question and receive an AI-generated response.

I implemented this in two ways:

- Using the OpenAI API
- Using Ollama to run a model locally

The goal of this project was to understand how to connect to LLMs, send prompts, receive responses, and compare cloud-based versus local model usage.

## 2nd Project: Language Learning Tool

This project is an upgraded version of the question-and-answer tool and demonstrates how LLMs can use tools and memory.

The tool helps users learn one of three supported languages (french, chinese and english). It teaches the user new words, saves the words they have learned, and remembers the most recent word taught for each language.

When the user returns to the same language, the tool can remind them of the last word they learned before continuing with new vocabulary.

This project demonstrates:

- Tool usage with LLMs
- Simple memory/persistence and tool calling
- Personalized learning
- User-specific language tracking

## 2nd Project 2.0: LLM Conversation Simulator

This was a fun experimental project built with Python.

The script calls both Claude and GPT and allows the two LLMs to have a conversation with each other. In this case, the conversation was focused on medicine.

[Output](resources/doc_conversation.txt)


## 3rd Project: Audio Transcriber

![Audio Transcriber](resources/audio_transcriber.png)

This project allows users to upload or record audio and provide a custom prompt describing what they want done with the transcription. It used hugging face open source models

The tool transcribes the audio and then formats the output based on the user’s request. For example, the user can ask it to:

- Summarize the audio
- Create meeting notes
- Extract action points
- Clean up the transcription into readable text

This project combines audio transcription with LLM-based formatting and summarization.


## 3rd Project 2.0: Synthetic Data Generator

![Synthetic Data Generator](resources/synthetic_data_generator.png)

This is a learning project that uses an open-source language model from Hugging Face to generate synthetic data based on user-defined requirements. Users can specify details such as the country, sector, columns, and number of rows, and the model generates both the data rules and the final synthetic dataset.

The project runs locally depending on available compute resources and uses model quantization to reduce memory usage during inference.
