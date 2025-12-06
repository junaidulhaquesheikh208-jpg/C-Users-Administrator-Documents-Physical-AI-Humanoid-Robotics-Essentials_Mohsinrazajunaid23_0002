# Claude Code + Gemini Free Setup Guide

## Prerequisites
*   Google Account (for Gemini API)
*   Anthropic Account (for Claude) - *Note: Claude Code usually requires an Anthropic API Key, but we can use Gemini as a fallback or alternative if supported by the tooling.*

## Step 1: Get Gemini API Key
1.  Go to [Google AI Studio](https://aistudio.google.com/).
2.  Click "Get API key".
3.  Create a key in a new project.
4.  Copy the key.

## Step 2: Configure Environment
Create a `.env` file in your project root:
```env
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_key_here_if_using_openai
ANTHROPIC_API_KEY=your_anthropic_key_here
```

## Step 3: Setup Spec-Kit Plus
(Assuming Spec-Kit Plus is a tool provided by Panaversity)
1.  Follow the installation instructions for Spec-Kit Plus.
2.  Configure it to use the Gemini API key if it supports it.

## Step 4: Using Claude Code
1.  Install Claude Code (if it's a CLI tool):
    ```bash
    npm install -g @anthropic-ai/claude-code
    ```
2.  Authenticate:
    ```bash
    claude login
    ```
3.  Start coding:
    ```bash
    claude "Create a new chapter on Inverse Kinematics"
    ```

## Step 5: Free Tier Limitations
*   **Gemini**: Generous free tier, but rate limits apply. Good for content generation.
*   **Claude**: API usage is paid. If you have "Claude Code" access via a specific program, follow those specific auth steps.
