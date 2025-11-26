# Implementation Plan

- [x] 1. Create basic HTML structure and styling foundation


  - Create single `index.html` file with DOCTYPE and meta tags
  - Include Tailwind CSS CDN and Google Fonts (Inter) in head section
  - Set up custom Tailwind configuration for brand colors (indigo-700, lime-400, yellow-400)
  - Create main app container with light background (gray-50)
  - Add custom CSS for loading spinner animations
  - _Requirements: 10.1, 10.2, 10.3, 10.4, 10.8_

- [x] 2. Build sticky header component


  - Create sticky header with "Professionalize.me" title
  - Add transformation icon (arrow/swap visual) to header
  - Add settings icon button for API key access
  - Apply proper styling with shadows and positioning
  - _Requirements: 15.1, 15.2, 15.4_



- [ ] 3. Build two-panel layout structure
  - Create main container with flexbox/grid for two-panel layout
  - Create left panel for input textarea
  - Create right panel for output textarea
  - Apply rounded corners (rounded-xl) and box shadows (shadow-lg) to panels
  - Add responsive classes for mobile stacking (input, controls, output)

  - _Requirements: 11.1, 12.1_

- [ ] 4. Implement input and output text areas
  - Create multi-line textarea for input with dynamic label
  - Create non-editable textarea for output with dynamic label
  - Add placeholder text to both areas
  - Set max length of 5000 characters for input
  - Add character count indicator below input


  - Apply consistent styling with brand colors
  - _Requirements: 2.1, 2.2, 2.5, 3.1, 3.4_

- [ ] 5. Build central control bar
  - Create central control bar positioned between input and output panels
  - Add direction toggle control with two options (Gen-Z → Professional, Professional → Gen-Z)
  - Style direction toggle with visual indicators (blue for Professional, lime/yellow for Gen-Z)
  - Add tone selector dropdown/chips


  - Add prominent translate button
  - Add swap button with crossed arrows icon
  - Ensure control bar is vertically centered on desktop, stacked on mobile
  - _Requirements: 1.1, 4.1, 5.1, 6.1, 11.2, 11.3_

- [ ] 6. Implement state management system
  - Create global `state` object with all required properties
  - Implement `updateState()` function to merge state updates


  - Implement `syncUIWithState()` function to update UI based on state
  - Add event listeners for input changes to update state
  - Add event listener for direction toggle to update state
  - Add event listener for tone selector to update state
  - Add event listener for API key input to update state
  - _Requirements: 1.2, 2.2, 5.4, 7.2_

- [ ] 7. Implement direction toggle functionality
  - Create `updateDirection()` function
  - Implement logic to reset tone to default when direction changes

  - Create `getDefaultTone()` function for each direction
  - Implement `updateLabels()` function to change input/output labels based on direction
  - Wire up direction toggle to state updates
  - _Requirements: 1.2, 1.3, 1.4, 5.6_

- [ ]* 7.1 Write property test for direction selection
  - **Property 1: Direction selection persistence**
  - **Validates: Requirements 1.2**

- [x] 8. Implement tone selector with dynamic options


  - Create tone options for Gen-Z-to-Professional: "Chill", "Slightly Formal", "Corporate Jargon"
  - Create tone options for Professional-to-Gen-Z: "Casual", "Very Chill", "Meme-Speak"
  - Implement `updateToneOptions()` function to change options based on direction
  - Wire up tone selector to state updates
  - _Requirements: 5.2, 5.3, 5.4_

- [ ]* 8.1 Write property test for tone selection
  - **Property 4: Tone selection persistence**
  - **Validates: Requirements 5.4**



- [ ] 9. Implement input validation logic
  - Create `validateInput()` function for text validation
  - Add empty/whitespace check
  - Add 5000 character limit check
  - Create `validateApiKey()` function for API key validation
  - Add empty check and basic format validation
  - _Requirements: 2.4, 7.4_

- [ ]* 9.1 Write property test for input validation
  - **Property 2: Input length validation**

  - **Validates: Requirements 2.2**

- [ ] 10. Implement button state management
  - Create `updateButtonState()` function
  - Implement logic to enable/disable translate button based on input, API key, and loading state
  - Implement logic to enable/disable swap button based on output existence
  - Add visual feedback (opacity, cursor) for disabled states
  - Wire up button state updates to state changes
  - _Requirements: 4.2, 4.3, 4.4, 6.5_

- [ ]* 10.1 Write property test for button state logic
  - **Property 3: Button state reflects input validity**
  - **Validates: Requirements 4.2, 4.4**

- [x] 11. Implement API prompt construction

  - Create `constructPrompt()` function
  - Define prompts object with all direction and tone combinations
  - Implement prompt template that combines instruction, input text, and direction
  - Add default fallback handling
  - _Requirements: 5.5, 9.3_

- [ ]* 11.1 Write property test for tone inclusion in prompt
  - **Property 5: Tone inclusion in API prompt**
  - **Validates: Requirements 5.5**

- [ ]* 11.2 Write property test for prompt construction completeness
  - **Property 10: Prompt construction completeness**
  - **Validates: Requirements 9.3**

- [ ]* 11.3 Write unit tests for prompt construction
  - Test each tone produces correct instructions for each direction
  - Test prompt includes input text
  - Test all 6 tone/direction combinations



- [ ] 12. Implement Gemini API integration
  - Create `callGeminiAPI()` function with retry logic
  - Implement fetch request to Gemini API endpoint
  - Add API key as URL parameter
  - Construct request body with contents array and generationConfig
  - Implement exponential backoff for retries (max 2 retries)
  - Add timeout handling (30 seconds)
  - Handle rate limit errors (429 status)
  - _Requirements: 7.3, 9.1, 9.2_

- [ ]* 12.1 Write property test for API key inclusion
  - **Property 8: API key inclusion in requests**
  - **Validates: Requirements 7.3**

- [ ]* 12.2 Write unit tests for API request structure
  - Test correct endpoint is used
  - Test correct model name is specified
  - Test request body structure matches Gemini API format

  - Test API key is in URL parameter

- [ ] 13. Implement API response handling
  - Create `extractTextFromResponse()` function
  - Parse response to extract translated text from candidates array
  - Add error handling for malformed responses
  - Implement validation that text exists in response
  - _Requirements: 9.4_

- [ ]* 13.1 Write property test for response extraction
  - **Property 11: Response extraction**
  - **Validates: Requirements 9.4**

- [ ]* 13.2 Write unit tests for response extraction
  - Test extraction from valid response structure


  - Test error handling for missing candidates
  - Test error handling for missing text field

- [ ] 14. Implement main translation handler
  - Create `handleTranslation()` async function
  - Add input validation with error state updates
  - Add API key validation with error state updates
  - Set loading state before API call
  - Call `constructPrompt()` with current input, direction, and tone
  - Call `callGeminiAPI()` with prompt and API key
  - Update state with translated output on success
  - Clear loading state after completion
  - Wire up function to translate button click event
  - _Requirements: 4.5, 9.3, 9.4_

- [x]* 14.1 Write unit tests for translation handler

  - Test validation errors prevent API calls
  - Test loading state is set during translation
  - Test successful translation updates output
  - Test loading state clears after completion

- [ ] 15. Implement comprehensive error handling
  - Add try-catch block in `handleTranslation()`
  - Implement error type detection (network, API, rate limit, invalid response)
  - Create appropriate error messages for each error type
  - Update state with error information
  - Ensure loading state clears on error
  - _Requirements: 9.5, 13.4, 14.1, 14.2, 14.3_

- [ ]* 15.1 Write property test for error message display
  - **Property 12: Error message display**
  - **Validates: Requirements 9.5**

- [ ]* 15.2 Write property test for error banner display
  - **Property 13: Error banner display**
  - **Validates: Requirements 13.2**

- [ ]* 15.3 Write property test for error type handling
  - **Property 14: Error state handling**
  - **Validates: Requirements 14.1, 14.3**

- [ ]* 15.4 Write property test for UI recovery
  - **Property 15: UI recovery after errors**
  - **Validates: Requirements 14.4**

- [x]* 15.5 Write unit tests for error handling


  - Test network error produces correct message
  - Test API error produces correct message
  - Test rate limit error produces correct message
  - Test invalid response error produces correct message
  - Test UI remains functional after errors

- [ ] 16. Implement UI update functions
  - Create `updateOutputDisplay()` function
  - Show/hide loading spinner based on loading state
  - Update output textarea with translated text
  - Enable/disable copy and swap buttons based on output presence
  - Create `updateErrorDisplay()` function
  - Show/hide error banner at top of screen based on error state
  - Display error message text with red styling
  - Create `updateLabels()` function to update input/output labels based on direction
  - Wire up functions to state changes
  - _Requirements: 3.2, 3.3, 3.4, 6.5, 8.4, 13.2, 13.3, 14.4_


- [ ]* 16.1 Write unit tests for UI updates
  - Test loading spinner shows during API call
  - Test output displays after successful translation
  - Test copy button disabled when output empty
  - Test swap button disabled when output empty
  - Test error banner displays when error exists
  - Test labels update based on direction

- [ ] 17. Implement swap functionality
  - Create `swapInputOutput()` function
  - Check if output exists before swapping
  - Exchange input and output text
  - Reverse translation direction
  - Reset tone to default for new direction
  - Wire up function to swap button click event
  - _Requirements: 6.2, 6.3_

- [x]* 17.1 Write property test for swap functionality

  - **Property 6: Swap exchanges content and direction**
  - **Validates: Requirements 6.2, 6.3**

- [ ]* 17.2 Write unit tests for swap functionality
  - Test swap exchanges input and output
  - Test swap reverses direction
  - Test swap resets tone to default
  - Test swap button disabled when no output

- [ ] 18. Implement API key settings
  - Create settings modal/dropdown component
  - Add API key input field (password type)
  - Implement `toggleSettings()` function
  - Wire up settings icon click to show/hide settings
  - Implement API key storage in localStorage
  - Load API key from localStorage on page load
  - _Requirements: 7.1, 7.2_


- [ ]* 18.1 Write property test for API key storage
  - **Property 7: API key storage**
  - **Validates: Requirements 7.2**

- [ ]* 18.2 Write unit tests for API key settings
  - Test settings modal shows/hides on icon click
  - Test API key is saved to localStorage
  - Test API key is loaded from localStorage on page load

- [ ] 19. Implement clipboard copy functionality
  - Create `copyToClipboard()` async function
  - Use Clipboard API (navigator.clipboard.writeText)
  - Implement fallback method for older browsers (textarea + execCommand)
  - Create `showCopyFeedback()` function for visual confirmation
  - Update copy button text to "✓ Copied!" temporarily
  - Reset button after 2 seconds
  - Wire up function to copy button click event
  - _Requirements: 8.2, 8.3_


- [ ]* 19.1 Write property test for clipboard copy
  - **Property 9: Clipboard copy functionality**
  - **Validates: Requirements 8.2**

- [ ]* 19.2 Write unit tests for clipboard functionality
  - Test Clipboard API is called with correct text

  - Test fallback method works when Clipboard API unavailable
  - Test visual feedback appears after copy
  - Test feedback clears after timeout

- [ ] 20. Implement character count and limit enforcement
  - Add character count display that updates on input
  - Show count as "X / 5000 characters"
  - Add visual warning when approaching limit (e.g., orange at 4500)



  - Add visual error when limit exceeded (red at 5000+)
  - Prevent submission when over limit
  - _Requirements: 2.2_

- [ ] 21. Add loading and empty states
  - Create loading spinner SVG or CSS animation
  - Position spinner in output area center
  - Add empty state placeholder text for output area
  - Add empty state styling for initial load
  - Ensure smooth transitions between states
  - Style loading spinner with brand colors
  - _Requirements: 3.2, 3.4, 13.1_

- [ ] 22. Implement error banner component
  - Create error banner container at top of page
  - Style with red background (red-500) and white text
  - Add close button to dismiss errors
  - Implement auto-dismiss when user takes corrective action
  - Ensure banner is non-intrusive and doesn't block content
  - _Requirements: 13.2, 13.3_

- [ ] 23. Implement accessibility features
  - Add ARIA labels to all input fields
  - Add ARIA live region for error messages
  - Add ARIA busy state during loading
  - Ensure proper focus management (focus input on load)
  - Add keyboard support (Enter key submits)
  - Test tab order is logical
  - Verify color contrast meets WCAG AA standards
  - Add descriptive alt text for icons
  - _Requirements: 10.7_

- [ ]* 23.1 Write unit tests for accessibility
  - Test ARIA labels are present
  - Test ARIA live region updates with errors
  - Test keyboard navigation works
  - Test Enter key triggers translation

- [ ] 24. Polish responsive design and mobile experience
  - Test layout on mobile viewport sizes (320px, 375px, 414px)
  - Ensure vertical stacking works correctly on mobile
  - Adjust textarea heights for mobile
  - Ensure buttons are touch-friendly (min 44px height)
  - Test with mobile keyboard visible
  - Adjust spacing and padding for mobile
  - Test all functionality works on mobile
  - _Requirements: 2.3, 12.1, 12.2, 12.3, 12.4_

- [ ] 25. Add visual polish and branding
  - Apply brand colors consistently (indigo-700, lime-400, yellow-400)
  - Add smooth CSS transitions for all state changes
  - Ensure direction toggle has satisfying visual effects
  - Add hover effects to all interactive elements
  - Ensure swap button has satisfying hover/click effect
  - Add subtle animations for loading states
  - Test visual hierarchy is clear
  - _Requirements: 1.5, 6.4, 10.2, 10.3, 10.5, 10.6_

- [ ] 26. Add final polish and optimizations
  - Add meta description and favicon
  - Test in multiple browsers (Chrome, Firefox, Safari, Edge)
  - Verify all error messages are user-friendly
  - Add helpful placeholder text to all inputs
  - Test complete user flow end-to-end
  - Optimize Tailwind classes (remove unused if needed)
  - Add comments to code for clarity
  - _Requirements: 10.7_

- [ ]* 26.1 Write integration tests for complete user flows
  - Test full translation flow from input to output
  - Test direction change flow
  - Test swap flow
  - Test error recovery flow
  - Test API key settings flow

- [ ] 27. Final checkpoint - Ensure all tests pass
  - Ensure all tests pass, ask the user if questions arise.
