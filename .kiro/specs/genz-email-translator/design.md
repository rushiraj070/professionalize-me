# Design Document

## Overview

The Gen-Z Email Translator (Professionalize.me) is a single-page web application that provides bidirectional translation between casual Gen-Z communication style and professional corporate language using the Gemini API. The application features a vibrant, modern interface with a two-panel layout (desktop/tablet) that clearly separates input and output, with a central control bar housing the translation controls.

The architecture follows a simple client-side pattern where all logic executes in the browser. The user provides their own Gemini API key through a settings interface. The application uses a light background with a professional blue/indigo primary color and vibrant lime/yellow secondary color to represent the Gen-Z influence, creating an energetic yet trustworthy aesthetic.

## Architecture

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Browser (Client)                      │
│                                                          │
│  ┌────────────────────────────────────────────────────┐ │
│  │           Single HTML File (index.html)            │ │
│  │                                                     │ │
│  │  ┌──────────────────────────────────────────────┐ │ │
│  │  │         Sticky Header (Title + Settings)     │ │ │
│  │  └──────────────────────────────────────────────┘ │ │
│  │                                                     │ │
│  │  ┌──────────────┐  ┌──────────────┐              │ │
│  │  │  Input Panel │  │ Output Panel │              │ │
│  │  │  (Left)      │  │  (Right)     │              │ │
│  │  └──────────────┘  └──────────────┘              │ │
│  │         │                  │                       │ │
│  │         └────┬─────────────┘                      │ │
│  │              │                                     │ │
│  │  ┌───────────▼──────────────┐                    │ │
│  │  │   Central Control Bar    │                    │ │
│  │  │  (Direction, Tone, Swap) │                    │ │
│  │  └──────────────────────────┘                    │ │
│  │              │                                     │ │
│  │  ┌───────────▼──────────────┐                    │ │
│  │  │      State Manager       │                    │ │
│  │  └───────────┬──────────────┘                    │ │
│  │              │                                     │ │
│  │  ┌───────────▼──────────────┐                    │ │
│  │  │       API Client         │                    │ │
│  │  └──────────────────────────┘                    │ │
│  │                                                     │ │
│  │  ┌──────────────────────┐                        │ │
│  │  │  Tailwind CSS        │                        │ │
│  │  │  (CDN + Custom)      │                        │ │
│  │  └──────────────────────┘                        │ │
│  └─────────────────────────────┘                      │
└──────────────────────────┬──────────────────────────────┘
                           │
                           │ HTTPS
                           ▼
              ┌────────────────────────┐
              │   Gemini API Service   │
              │  (Google Cloud)        │
              └────────────────────────┘
```

### Component Breakdown

1. **Sticky Header**: Application title, transformation icon, settings access
2. **Input Panel**: Text area for source text (left side on desktop)
3. **Output Panel**: Text area for translated text (right side on desktop)
4. **Central Control Bar**: Direction toggle, tone selector, translate button, swap button
5. **State Manager**: Tracks application state (input, output, direction, tone, API key, loading)
6. **API Client**: Handles communication with Gemini API
7. **Styling**: Tailwind CSS with custom configuration for brand colors

## Components and Interfaces

### 1. UI Components

#### Sticky Header Component
- **Purpose**: Provides branding and access to settings
- **Properties**:
  - Title: "Professionalize.me"
  - Transformation icon (arrow/swap visual)
  - Settings icon button
  - Sticky positioning
- **Events**:
  - Settings icon `click`: Opens API key input modal/dropdown

#### Direction Toggle Component
- **Purpose**: Allows user to select translation direction
- **Properties**:
  - Two options: "Gen-Z → Professional" and "Professional → Gen-Z"
  - Visual indicators: blue for Professional, lime/yellow for Gen-Z
  - Large, stylized toggle or segmented control
- **States**:
  - Gen-Z-to-Professional (default)
  - Professional-to-Gen-Z
- **Events**:
  - `change`: Updates direction in state, updates UI labels, resets tone to default

#### Input Panel Component
- **Purpose**: Accepts source text from user
- **Properties**:
  - Multi-line textarea
  - Dynamic label based on direction
  - Max length: 5000 characters
  - Placeholder text: "Start typing your email here..."
  - Rounded corners (rounded-xl)
  - Box shadow (shadow-lg)
- **Events**:
  - `input`: Updates state and validates button enablement
  - `focus`/`blur`: Visual feedback

#### Output Panel Component
- **Purpose**: Displays translated text
- **Properties**:
  - Non-editable textarea
  - Dynamic label based on direction
  - Loading spinner/skeleton state
  - Placeholder text when empty
  - Rounded corners (rounded-xl)
  - Box shadow (shadow-lg)
- **States**:
  - Empty (initial) - shows placeholder
  - Loading (API request in progress) - shows spinner
  - Populated (translation complete) - shows text
  - Error (API failure) - shows error state
- **Layout**:
  - Right side on desktop/tablet
  - Below controls on mobile

#### Tone Selector Component
- **Purpose**: Allows user to select output style modifier
- **Properties**:
  - Dynamic options based on direction
  - Gen-Z→Professional: "Chill", "Slightly Formal", "Corporate Jargon"
  - Professional→Gen-Z: "Casual", "Very Chill", "Meme-Speak"
  - Dropdown or chip group
  - Located in central control bar
- **Events**:
  - `change`: Updates selected tone in state

#### Translate Button Component
- **Purpose**: Triggers translation
- **Properties**:
  - Prominent styling with primary color
  - Located in central control bar
  - Disabled states
- **Enabled when**:
  - Input is not empty
  - API key is provided
  - No request is in progress
- **Events**:
  - `click`: Initiates API request

#### Swap Button Component
- **Purpose**: Exchanges input/output and reverses direction
- **Properties**:
  - Universal swap icon (crossed arrows)
  - Located in central control bar
  - Satisfying hover/click effect
  - Disabled when no output exists
- **Events**:
  - `click`: Swaps input/output text, reverses direction

#### Copy Button Component
- **Purpose**: Copies translated output to clipboard
- **Properties**:
  - Small button adjacent to output area
  - Disabled when output is empty
  - Text changes to "Copied!" on success
- **Events**:
  - `click`: Copies text to clipboard using Clipboard API

#### API Key Settings Component
- **Purpose**: Accepts user's Gemini API key
- **Properties**:
  - Text input (password type for security)
  - Accessible via settings icon in header
  - Modal or dropdown presentation
  - Placeholder text with guidance
- **Events**:
  - `input`: Stores key in state
  - `blur`: Validates key format (basic check)

### 2. State Management

```javascript
const appState = {
  inputText: '',
  outputText: '',
  direction: 'genz-to-professional', // or 'professional-to-genz'
  apiKey: '',
  selectedTone: 'Slightly Formal', // default for genz-to-professional
  isLoading: false,
  error: null,
  showSettings: false
};
```

**State Update Functions**:
- `updateInputText(text)`: Updates input text and validates button state
- `updateOutputText(text)`: Updates output text
- `updateDirection(direction)`: Updates direction, resets tone, updates UI labels
- `updateApiKey(key)`: Stores API key
- `updateTone(tone)`: Updates selected tone
- `setLoading(isLoading)`: Manages loading state
- `setError(error)`: Manages error state
- `toggleSettings()`: Shows/hides API key settings
- `swapInputOutput()`: Exchanges input/output, reverses direction

### 3. API Client

#### Gemini API Integration

**Endpoint**: `https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent`

**Request Structure**:
```javascript
{
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'x-goog-api-key': userProvidedApiKey
  },
  body: JSON.stringify({
    contents: [{
      parts: [{
        text: constructPrompt(inputText, direction, selectedTone)
      }]
    }],
    generationConfig: {
      temperature: 0.7,
      maxOutputTokens: 2048
    }
  })
}
```

**Prompt Construction**:
```javascript
function constructPrompt(inputText, direction, tone) {
  const prompts = {
    'genz-to-professional': {
      'Chill': 'Convert this casual Gen-Z text into professional business language with a relaxed but appropriate tone. Remove slang, emojis, and casual grammar while maintaining a friendly professional voice.',
      'Slightly Formal': 'Convert this casual Gen-Z text into professional business language. Remove slang, emojis, and casual grammar. Use proper punctuation and formal vocabulary while maintaining the core meaning.',
      'Corporate Jargon': 'Convert this casual Gen-Z text into highly formal corporate language. Use business jargon, formal vocabulary, and corporate speak. Make it sound like a C-suite executive wrote it.'
    },
    'professional-to-genz': {
      'Casual': 'Convert this professional text into casual Gen-Z language. Add some slang and informal grammar while keeping it readable and maintaining the core message.',
      'Very Chill': 'Convert this professional text into very casual Gen-Z language. Use lots of slang, abbreviations, and informal grammar. Make it sound like texting a friend.',
      'Meme-Speak': 'Convert this professional text into Gen-Z meme language. Use internet slang, meme references, and very casual grammar. Make it funny and relatable.'
    }
  };
  
  const instruction = prompts[direction][tone];
  
  return `${instruction}\n\nInput text:\n${inputText}\n\nTranslated version:`;
}
```

**Response Handling**:
- Extract text from `response.candidates[0].content.parts[0].text`
- Handle errors (network, API errors, invalid responses)
- Update UI with result or error message

### 4. Error Handling Module

**Error Types**:
1. **Missing API Key**: "Please provide your Gemini API key in settings to use the translator."
2. **Empty Input**: "Please enter some text to translate."
3. **Network Error**: "Unable to connect to the translation service. Please check your internet connection."
4. **API Error**: "Translation failed: [error message from API]"
5. **Rate Limit Error**: "API rate limit reached. Please wait 30 seconds and try again."
6. **Invalid Response**: "Received an unexpected response from the translation service."

**Error Display**:
- Non-intrusive error banner at top of screen
- Red color (red-500) with clear messaging
- Error state clears when user takes corrective action
- Errors don't block UI - user can retry immediately

## Data Models

### Application State Model

```typescript
interface AppState {
  inputText: string;              // User's source text
  outputText: string;             // AI-generated translated text
  direction: TranslationDirection; // Current translation direction
  apiKey: string;                 // User's Gemini API key
  selectedTone: string;           // Selected tone modifier
  isLoading: boolean;             // API request in progress
  error: ErrorState | null;       // Current error, if any
  showSettings: boolean;          // Settings modal visibility
}

type TranslationDirection = 'genz-to-professional' | 'professional-to-genz';

interface ErrorState {
  type: 'api_key' | 'empty_input' | 'network' | 'api_error' | 'rate_limit' | 'invalid_response';
  message: string;
}
```

### API Request Model

```typescript
interface GeminiRequest {
  contents: Array<{
    parts: Array<{
      text: string;
    }>;
  }>;
  generationConfig?: {
    temperature?: number;
    maxOutputTokens?: number;
  };
}

interface GeminiResponse {
  candidates: Array<{
    content: {
      parts: Array<{
        text: string;
      }>;
    };
  }>;
}
```

## C
orrectness Properties

*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

Based on the acceptance criteria analysis and property reflection, the following correctness properties must hold:

**Property 1: Direction selection persistence**
*For any* translation direction selected by the user, the application should store that selection and update all UI labels to reflect the current direction.
**Validates: Requirements 1.2**

**Property 2: Input length validation**
*For any* text input up to 5000 characters, the application should accept and store the text without truncation or errors.
**Validates: Requirements 2.2**

**Property 3: Button state reflects input validity**
*For any* application state, the translate button should be enabled if and only if the input is non-empty, an API key is provided, and no request is in progress.
**Validates: Requirements 4.2, 4.4**

**Property 4: Tone selection persistence**
*For any* tone option selected by the user, the application should store that selection and maintain it until changed.
**Validates: Requirements 5.4**

**Property 5: Tone inclusion in API prompt**
*For any* translation request, the constructed API prompt should include the selected tone modifier's instructions.
**Validates: Requirements 5.5**

**Property 6: Swap exchanges content and direction**
*For any* non-empty input and output pair, clicking the swap button should exchange the input and output text and reverse the translation direction.
**Validates: Requirements 6.2, 6.3**

**Property 7: API key storage**
*For any* API key entered by the user, the application should store it in memory for use in subsequent API requests.
**Validates: Requirements 7.2**

**Property 8: API key inclusion in requests**
*For any* API request, if an API key is stored, the application should include it in the request headers with the correct header name.
**Validates: Requirements 7.3**

**Property 9: Clipboard copy functionality**
*For any* non-empty translated output text, clicking the copy button should successfully copy that exact text to the system clipboard.
**Validates: Requirements 8.2**

**Property 10: Prompt construction completeness**
*For any* input text, translation direction, and selected tone, the constructed API prompt should include all three elements.
**Validates: Requirements 9.3**

**Property 11: Response extraction**
*For any* valid Gemini API response, the application should correctly extract the translated text from the response structure.
**Validates: Requirements 9.4**

**Property 12: Error message display**
*For any* API request failure (network error, API error, or invalid response), the application should display a user-friendly error message.
**Validates: Requirements 9.5**

**Property 13: Error banner display**
*For any* error condition, the application should display an error banner at the top of the screen with appropriate messaging.
**Validates: Requirements 13.2**

**Property 14: Error state handling**
*For any* error condition (missing API key, invalid API key, network failure, or API error), the application should display an appropriate error message specific to that error type.
**Validates: Requirements 14.1, 14.3**

**Property 15: UI recovery after errors**
*For any* error state, the application should restore the UI to a usable state where the user can modify inputs and retry the operation.
**Validates: Requirements 14.4**

## Technical Design

### File Structure

The application consists of a single `index.html` file with the following structure:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Professionalize.me - Gen-Z Email Translator</title>
  
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  
  <!-- Google Fonts - Inter -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  
  <!-- Custom Tailwind Configuration -->
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            'primary': '#4338ca', // indigo-700
            'secondary': '#a3e635', // lime-400
            'genz': '#facc15', // yellow-400
          },
          fontFamily: {
            'sans': ['Inter', 'system-ui', 'sans-serif']
          }
        }
      }
    }
  </script>
  
  <!-- Inline Custom Styles -->
  <style>
    /* Loading spinner animation */
    /* Custom shadows and effects */
  </style>
</head>
<body class="bg-gray-50 font-sans">
  <!-- Sticky Header -->
  <!-- Error Banner -->
  <!-- Main Container (Two-Panel Layout) -->
  <!--   Input Panel (Left) -->
  <!--   Central Control Bar -->
  <!--   Output Panel (Right) -->
  <!-- Settings Modal -->
  
  <!-- Inline JavaScript -->
  <script>
    // Application code here
  </script>
</body>
</html>
```

### JavaScript Architecture

#### Core Utility Functions

**1. State Management**

```javascript
const state = {
  inputText: '',
  outputText: '',
  direction: 'genz-to-professional',
  apiKey: localStorage.getItem('gemini-api-key') || '',
  selectedTone: 'Slightly Formal',
  isLoading: false,
  error: null,
  showSettings: false
};

function updateState(updates) {
  Object.assign(state, updates);
  syncUIWithState();
}

function syncUIWithState() {
  updateButtonState();
  updateOutputDisplay();
  updateErrorDisplay();
  updateLabels();
  updateToneOptions();
}
```

**2. Input Validation**

```javascript
function validateInput(text) {
  if (!text || text.trim().length === 0) {
    return { valid: false, error: 'Please enter some text to translate.' };
  }
  if (text.length > 5000) {
    return { valid: false, error: 'Text exceeds 5000 character limit.' };
  }
  return { valid: true };
}

function validateApiKey(key) {
  if (!key || key.trim().length === 0) {
    return { valid: false, error: 'Please provide your Gemini API key in settings.' };
  }
  if (key.length < 20) {
    return { valid: false, error: 'API key appears to be invalid.' };
  }
  return { valid: true };
}
```

**3. Direction and Swap Functions**

```javascript
function updateDirection(newDirection) {
  updateState({ 
    direction: newDirection,
    selectedTone: getDefaultTone(newDirection)
  });
}

function getDefaultTone(direction) {
  return direction === 'genz-to-professional' ? 'Slightly Formal' : 'Casual';
}

function swapInputOutput() {
  if (!state.outputText) return;
  
  const newDirection = state.direction === 'genz-to-professional' 
    ? 'professional-to-genz' 
    : 'genz-to-professional';
  
  updateState({
    inputText: state.outputText,
    outputText: state.inputText,
    direction: newDirection,
    selectedTone: getDefaultTone(newDirection)
  });
}
```

**4. API Communication**

```javascript
async function callGeminiAPI(prompt, apiKey, retries = 2) {
  const endpoint = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-preview-09-2025:generateContent';
  
  const requestBody = {
    contents: [{
      parts: [{ text: prompt }]
    }],
    generationConfig: {
      temperature: 0.7,
      maxOutputTokens: 2048
    }
  };
  
  for (let attempt = 0; attempt <= retries; attempt++) {
    try {
      const response = await fetch(`${endpoint}?key=${apiKey}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(requestBody)
      });
      
      if (!response.ok) {
        if (response.status === 429) {
          throw new Error('RATE_LIMIT');
        }
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.error?.message || `API error: ${response.status}`);
      }
      
      const data = await response.json();
      return extractTextFromResponse(data);
      
    } catch (error) {
      if (attempt === retries) throw error;
      await new Promise(resolve => setTimeout(resolve, Math.pow(2, attempt) * 1000));
    }
  }
}

function extractTextFromResponse(response) {
  try {
    const text = response.candidates[0].content.parts[0].text;
    if (!text) throw new Error('No text in API response');
    return text.trim();
  } catch (error) {
    throw new Error('Invalid response format from API');
  }
}
```

**5. Translation Handler**

```javascript
async function handleTranslation() {
  const inputValidation = validateInput(state.inputText);
  if (!inputValidation.valid) {
    updateState({ error: { type: 'empty_input', message: inputValidation.error } });
    return;
  }
  
  const keyValidation = validateApiKey(state.apiKey);
  if (!keyValidation.valid) {
    updateState({ error: { type: 'api_key', message: keyValidation.error } });
    return;
  }
  
  updateState({ isLoading: true, error: null, outputText: '' });
  
  try {
    const prompt = constructPrompt(state.inputText, state.direction, state.selectedTone);
    const translatedText = await callGeminiAPI(prompt, state.apiKey);
    updateState({ outputText: translatedText, isLoading: false });
  } catch (error) {
    let errorType = 'api_error';
    let errorMessage = 'Translation failed. Please try again.';
    
    if (error.message === 'RATE_LIMIT') {
      errorType = 'rate_limit';
      errorMessage = 'API rate limit reached. Please wait 30 seconds and try again.';
    } else if (error.message.includes('fetch') || error.message.includes('network')) {
      errorType = 'network';
      errorMessage = 'Unable to connect. Please check your internet connection.';
    } else if (error.message.includes('API key')) {
      errorType = 'api_key';
      errorMessage = 'Invalid API key. Please check your key in settings.';
    } else {
      errorMessage = `Translation failed: ${error.message}`;
    }
    
    updateState({ isLoading: false, error: { type: errorType, message: errorMessage } });
  }
}
```

**6. Clipboard Copy**

```javascript
async function copyToClipboard() {
  if (!state.outputText) return;
  
  try {
    await navigator.clipboard.writeText(state.outputText);
    showCopyFeedback();
  } catch (error) {
    const textarea = document.createElement('textarea');
    textarea.value = state.outputText;
    textarea.style.position = 'fixed';
    textarea.style.opacity = '0';
    document.body.appendChild(textarea);
    textarea.select();
    document.execCommand('copy');
    document.body.removeChild(textarea);
    showCopyFeedback();
  }
}

function showCopyFeedback() {
  const copyBtn = document.getElementById('copy-btn');
  const originalText = copyBtn.textContent;
  copyBtn.textContent = '✓ Copied!';
  setTimeout(() => { copyBtn.textContent = originalText; }, 2000);
}
```

### Application Flow Diagram

```mermaid
flowchart TD
    Start([User Opens App]) --> LoadUI[Display UI with Default State]
    LoadUI --> CheckKey{API Key Stored?}
    CheckKey -->|Yes| LoadKey[Load API Key from localStorage]
    CheckKey -->|No| WaitInput[Wait for User Input]
    LoadKey --> WaitInput
    
    WaitInput --> UserAction{User Action?}
    
    UserAction -->|Types Text| StoreInput[Store in state.inputText]
    StoreInput --> UpdateBtn[Update Button State]
    UpdateBtn --> WaitInput
    
    UserAction -->|Selects Direction| UpdateDir[Update Direction & Reset Tone]
    UpdateDir --> UpdateLabels[Update UI Labels]
    UpdateLabels --> WaitInput
    
    UserAction -->|Selects Tone| StoreTone[Store in state.selectedTone]
    StoreTone --> WaitInput
    
    UserAction -->|Clicks Settings| ShowSettings[Display API Key Input]
    ShowSettings --> EnterKey[User Enters API Key]
    EnterKey --> SaveKey[Save to localStorage & state]
    SaveKey --> WaitInput
    
    UserAction -->|Clicks Translate| Validate[Validate Input & API Key]
    
    Validate --> Valid{Valid?}
    Valid -->|No| ShowError[Display Error Banner]
    ShowError --> WaitInput
    
    Valid -->|Yes| SetLoading[Set isLoading = true]
    SetLoading --> ShowSpinner[Display Loading Spinner]
    ShowSpinner --> DisableBtn[Disable Translate Button]
    
    DisableBtn --> BuildPrompt[Construct API Prompt]
    BuildPrompt --> APICall[Call Gemini API with Retry]
    
    APICall --> APIResponse{API Response?}
    
    APIResponse -->|Success| Extract[Extract Translated Text]
    Extract --> UpdateOutput[Update state.outputText]
    UpdateOutput --> ClearLoading[Set isLoading = false]
    ClearLoading --> DisplayResult[Display Result in Output Area]
    DisplayResult --> EnableCopy[Enable Copy & Swap Buttons]
    EnableCopy --> WaitInput
    
    APIResponse -->|Rate Limit| HandleRateLimit[Create Rate Limit Error]
    APIResponse -->|Network Error| HandleNetError[Create Network Error]
    APIResponse -->|API Error| HandleAPIError[Create API Error]
    APIResponse -->|Invalid Response| HandleInvalidError[Create Invalid Response Error]
    
    HandleRateLimit --> SetError[Set state.error]
    HandleNetError --> SetError
    HandleAPIError --> SetError
    HandleInvalidError --> SetError
    
    SetError --> ClearLoading2[Set isLoading = false]
    ClearLoading2 --> ShowErrorBanner[Display Error Banner]
    ShowErrorBanner --> RestoreUI[Restore UI to Usable State]
    RestoreUI --> WaitInput
    
    UserAction -->|Clicks Copy| CopyClipboard[Copy Output to Clipboard]
    CopyClipboard --> ShowFeedback[Show "Copied!" Feedback]
    ShowFeedback --> WaitInput
    
    UserAction -->|Clicks Swap| CheckOutput{Output Exists?}
    CheckOutput -->|No| WaitInput
    CheckOutput -->|Yes| SwapContent[Exchange Input/Output]
    SwapContent --> ReverseDir[Reverse Direction]
    ReverseDir --> ResetTone[Reset Tone to Default]
    ResetTone --> WaitInput
    
    style Start fill:#4ade80
    style DisplayResult fill:#4ade80
    style ShowError fill:#ef4444
    style ShowErrorBanner fill:#ef4444
    style ShowSpinner fill:#fbbf24
    style CopyClipboard fill:#3b82f6
    style SwapContent fill:#a855f7
```

## Error Handling

### Error Types and Recovery

1. **Missing API Key Error**
   - **Trigger**: User clicks translate without entering API key
   - **Message**: "Please provide your Gemini API key in settings to use the translator."
   - **Recovery**: User clicks settings icon, enters API key

2. **Empty Input Error**
   - **Trigger**: User clicks translate with empty/whitespace input
   - **Message**: "Please enter some text to translate."
   - **Recovery**: User enters text, error clears automatically

3. **Character Limit Error**
   - **Trigger**: User enters more than 5000 characters
   - **Message**: "Text exceeds 5000 character limit. Please shorten your input."
   - **Recovery**: User reduces text length

4. **Network Error**
   - **Trigger**: Fetch request fails due to connectivity issues
   - **Message**: "Unable to connect. Please check your internet connection."
   - **Recovery**: User checks connection and retries

5. **API Authentication Error**
   - **Trigger**: API returns 401/403 status
   - **Message**: "Invalid API key. Please check your key in settings."
   - **Recovery**: User updates API key in settings

6. **API Rate Limit Error**
   - **Trigger**: API returns 429 status
   - **Message**: "API rate limit reached. Please wait 30 seconds and try again."
   - **Recovery**: User waits and retries (automatic backoff implemented)

7. **Invalid Response Error**
   - **Trigger**: API response doesn't match expected structure
   - **Message**: "Received an unexpected response. Please try again."
   - **Recovery**: User retries

### Error Display Strategy

- Errors appear in a banner at the top of the screen
- Error banner uses red background (red-500) with white text
- Errors automatically clear when user takes corrective action
- No blocking dialogs - errors are inline and non-intrusive
- Loading state prevents multiple simultaneous requests

## Testing Strategy

### Unit Testing Approach

The application will use **Vitest** as the testing framework for unit tests, chosen for its speed, modern API, and excellent support for vanilla JavaScript.

**Unit Test Coverage:**

1. **State Management Tests**
   - Test `updateState()` correctly merges state updates
   - Test `syncUIWithState()` triggers appropriate UI updates
   - Test direction changes reset tone to default

2. **Validation Tests**
   - Test `validateInput()` with empty, whitespace, valid, and oversized inputs
   - Test `validateApiKey()` with missing, short, and valid keys

3. **Prompt Construction Tests**
   - Test `constructPrompt()` includes input text for all directions and tones
   - Test each tone produces appropriate instructions for each direction

4. **Response Extraction Tests**
   - Test `extractTextFromResponse()` with valid responses
   - Test error handling for malformed responses

5. **Swap Functionality Tests**
   - Test `swapInputOutput()` exchanges content
   - Test swap reverses direction
   - Test swap resets tone to default

6. **UI Update Tests**
   - Test button state updates based on input/key/loading state
   - Test output display shows loading spinner during requests
   - Test error display shows/hides based on error state
   - Test labels update based on direction

7. **Clipboard Tests**
   - Test `copyToClipboard()` uses Clipboard API when available
   - Test fallback method for older browsers

### Property-Based Testing Approach

The application will use **fast-check** as the property-based testing library for JavaScript.

**Property-Based Test Configuration:**
- Each property test will run a minimum of 100 iterations
- Tests will use custom generators for realistic input data
- Each test will be tagged with a comment referencing the design document property

**Property Test Coverage:**

1. **Direction Selection Property Test**
   - Generate random direction selections
   - Verify direction is stored and UI labels update
   - **Feature: genz-email-translator, Property 1: Direction selection persistence**

2. **Input Length Property Test**
   - Generate random strings of length 0-5000
   - Verify application accepts all without errors
   - **Feature: genz-email-translator, Property 2: Input length validation**

3. **Button State Property Test**
   - Generate random combinations of input/key/loading states
   - Verify button enabled state matches expected logic
   - **Feature: genz-email-translator, Property 3: Button state reflects input validity**

4. **Tone Selection Property Test**
   - Generate random tone selections
   - Verify tone is stored and persisted correctly
   - **Feature: genz-email-translator, Property 4: Tone selection persistence**

5. **Tone Inclusion Property Test**
   - Generate random tone selections
   - Verify tone instructions appear in constructed prompt
   - **Feature: genz-email-translator, Property 5: Tone inclusion in API prompt**

6. **Swap Property Test**
   - Generate random input/output pairs
   - Verify swap exchanges content and reverses direction
   - **Feature: genz-email-translator, Property 6: Swap exchanges content and direction**

7. **API Key Storage Property Test**
   - Generate random API key strings
   - Verify keys are stored correctly in state
   - **Feature: genz-email-translator, Property 7: API key storage**

8. **API Key Header Property Test**
   - Generate random API keys and mock requests
   - Verify key appears in request URL parameter
   - **Feature: genz-email-translator, Property 8: API key inclusion in requests**

9. **Clipboard Copy Property Test**
   - Generate random output texts
   - Verify exact text is copied to clipboard
   - **Feature: genz-email-translator, Property 9: Clipboard copy functionality**

10. **Prompt Construction Property Test**
    - Generate random input texts, directions, and tone combinations
    - Verify all three appear in constructed prompt
    - **Feature: genz-email-translator, Property 10: Prompt construction completeness**

11. **Response Extraction Property Test**
    - Generate random valid API response structures
    - Verify text is correctly extracted
    - **Feature: genz-email-translator, Property 11: Response extraction**

12. **Error Display Property Test**
    - Generate random API failures
    - Verify error messages are displayed
    - **Feature: genz-email-translator, Property 12: Error message display**

13. **Error Banner Property Test**
    - Generate different error conditions
    - Verify error banner appears at top of screen
    - **Feature: genz-email-translator, Property 13: Error banner display**

14. **Error Type Property Test**
    - Generate different error conditions
    - Verify appropriate error messages for each type
    - **Feature: genz-email-translator, Property 14: Error state handling**

15. **UI Recovery Property Test**
    - Generate random error states
    - Verify UI returns to usable state after each error
    - **Feature: genz-email-translator, Property 15: UI recovery after errors**

### Testing Constraints

- Tests must not require actual API calls (use mocks/stubs)
- Tests must run in Node.js environment (no browser required for unit tests)
- Property tests should complete in under 10 seconds total
- All tests must be deterministic (no flaky tests)
- Tests should use minimal mocking to validate real functionality

## Performance Considerations

1. **API Call Optimization**
   - Implement exponential backoff for retries
   - Maximum 2 retry attempts to avoid long waits
   - Timeout after 30 seconds

2. **UI Responsiveness**
   - Debounce character count updates (100ms)
   - Use CSS transitions for smooth state changes
   - Lazy load Tailwind CSS from CDN

3. **Memory Management**
   - Clear error state when resolved
   - Store API key in localStorage for persistence
   - Minimal DOM manipulation

## Security Considerations

1. **API Key Handling**
   - Store in localStorage (user's own key)
   - Never log or expose in console
   - Use password input type for visual security

2. **Input Sanitization**
   - Escape HTML in error messages
   - Validate input length before API call
   - No eval() or innerHTML with user content

3. **HTTPS Only**
   - All API calls over HTTPS
   - Recommend hosting on HTTPS domain

## Accessibility

1. **Keyboard Navigation**
   - All interactive elements keyboard accessible
   - Logical tab order
   - Enter key submits form

2. **Screen Reader Support**
   - Proper ARIA labels on all inputs
   - ARIA live regions for error messages
   - Descriptive button text

3. **Visual Accessibility**
   - Sufficient color contrast (WCAG AA)
   - Focus indicators on all interactive elements
   - Readable font sizes (minimum 16px)

## Browser Compatibility

- **Target**: Modern browsers (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+)
- **Clipboard API**: Fallback for older browsers
- **Fetch API**: Native support (no polyfill needed for target browsers)
- **CSS**: Tailwind handles cross-browser compatibility
- **localStorage**: Widely supported in target browsers
