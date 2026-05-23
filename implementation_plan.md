# Gharbasket Implementation Plan

This document outlines the architecture and step-by-step implementation for Gharbasket, a web-based grocery store with a powerful AI-driven admin CRM, fully containerized with Docker and matched to the provided UI designs.

## Goal Description

Build a full-stack application with two distinct sections matching the provided premium UI designs:
1.  **User Section:** An e-commerce interface where customers can browse groceries, manage their cart, and purchase items.
2.  **Admin Section:** A CRM dashboard for the shop owner to track bills, sales, and user activity, enhanced by an AI chatbot/voicebot widget.

**Tech Stack:**
*   **Backend:** FastAPI (Python)
*   **Database:** MongoDB Atlas (Free Tier Cloud Cluster)
*   **Frontend Core:** React + TypeScript + Vite (Strictly NO JavaScript)
*   **Frontend UI:** **Tailwind CSS** (for rapid, exact matching of the designs), Recharts (for dashboard charts), and Lucide React (for icons).
*   **Authentication:** Custom JWT-based auth including Sign Up, Sign In, Forgot/Reset Password, and Google OAuth ("Login with Google").
*   **AI Integration:** Pipecat connected to **Grok API** to act as an intelligent CRM assistant. Free tier STT/TTS will be used for voice capabilities.
*   **Infrastructure:** Fully Dockerized. A single `docker-compose.yml` will orchestrate the frontend and backend containers. The backend image will include necessary audio libraries (`ffmpeg`) for Pipecat.

## Required Assets & User Actions

> [!IMPORTANT]
> The architectural details are fully resolved. Before or during execution, please ensure you have:
> 1.  **Tailwind Version:** Please confirm if you want to use the stable **Tailwind CSS v3** or if you have another preference.
> 2.  **Reference Folder:** Please create the folder with your UI reference images (including the logo) inside the `gharbasket` directory so I can access them.
> 3.  **Environment Variables:** Have your Grok API key and MongoDB Atlas connection string ready. I will prompt you for them when I set up the backend.

## Proposed Changes

### Phase 1: Infrastructure & Docker Setup
*   Create `Dockerfile` for the FastAPI backend (with `ffmpeg`).
*   Create `Dockerfile` for the Vite React TypeScript frontend.
*   Create a root `docker-compose.yml`.

### Phase 2: Foundation & Backend Setup
*   **Database Connection:** Connect FastAPI to MongoDB Atlas.
*   **Authentication API:** Build endpoints for Sign Up, Sign In, Forgot Password, Reset Password, and Google OAuth.
*   **Data Models:** Create schemas for `User`, `Product`, and `Bill`/`Order`.

### Phase 3: Frontend Setup & UI Framework
*   Initialize the strict TypeScript Vite React project in the `frontend` folder.
*   Install UI dependencies: `tailwindcss`, `react-router-dom`, `recharts`, `lucide-react`.
*   Configure Tailwind with the custom green and orange brand colors.
*   Build the Authentication UI (Login, Register, Forgot Password).

### Phase 4: Core Features & Dashboard UI
*   **User Shop:** Build product listing, shopping cart, and checkout flow based on the landing page design.
*   **Admin CRM:** Build the dashboard layout, integrate Recharts, and map data to the UI.

### Phase 5: Pipecat AI Integration
*   Set up a Pipecat pipeline in the backend using the Grok API.
*   Connect the Pipecat bot to MongoDB.
*   Build the sliding AI Assistant chat/voice widget in the frontend Admin dashboard.

## Verification Plan

### Automated/System Verification
1.  Verify that `docker-compose up` successfully builds and starts all containers.
2.  Verify hot-reloading works for both FastAPI and Vite inside the containers.

### Manual Verification
1.  Verify the UI matches the provided images perfectly across different screen sizes using Tailwind CSS.
2.  Verify that a user can successfully sign up, log in, add items to the cart, and checkout.
3.  Test the Admin AI Bot by typing/speaking specific questions using Grok API and verifying it responds with accurate MongoDB data.
