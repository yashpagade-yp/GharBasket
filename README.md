# Gharbasket 🛒

Gharbasket is a modern, full-stack web application designed for a grocery store. It features a complete e-commerce storefront for customers and a powerful CRM dashboard for administrators. The standout feature of this project is the integration of an AI-powered Voicebot/Chatbot within the admin dashboard to query customer data.

## Project Structure

This repository is split into two main sections:
*   **User Section:** The customer-facing storefront where users can browse groceries, manage carts, and checkout.
*   **Admin Section:** The CRM dashboard where the shop owner can track daily sales, monitor bills, and interact with the AI Assistant.

## Tech Stack

Gharbasket is built with a focus on modern technologies and free-tier accessibility:

### Frontend
*   **Framework:** React with Vite
*   **Language:** TypeScript (Strictly typed, no plain JS)
*   **Styling:** Tailwind CSS (matching custom premium UI designs)
*   **Icons & Charts:** Lucide React, Recharts

### Backend
*   **Framework:** FastAPI (Python)
*   **Database:** MongoDB Atlas (Cloud)
*   **Authentication:** Custom JWT system (Sign up, Sign in, Forgot/Reset password) & Google OAuth.

### AI & Voice Integration
*   **Framework:** Pipecat
*   **LLM Provider:** Grok API
*   **Features:** Real-time conversational AI capable of querying the CRM database.

### Infrastructure
*   **Containerization:** Docker & Docker Compose
*   *Note: Backend containers include system-level dependencies like `ffmpeg` to support real-time audio processing.*

## Setup & Installation

*Setup instructions will be added as the project executes.*
