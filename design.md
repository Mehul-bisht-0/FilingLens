# FilingLens Design Document

## UI/UX Design

### Color Palette
- **Primary**: #2563eb (Blue) - Trustworthy, professional
- **Secondary**: #10b981 (Green) - Verified status
- **Warning**: #f59e0b (Orange) - Partial verification
- **Danger**: #ef4444 (Red) - Contradicted claims
- **Background**: #f8fafc
- **Text**: #1e293b

### Typography
- **Headings**: Inter, 600 weight
- **Body**: Inter, 400 weight
- **Code**: Roboto Mono

### Layout

#### Main Dashboard
1. **Left Sidebar**:
   - Company search
   - Filing selector
   - Recent queries
2. **Main Content**:
   - Chat interface
   - Answer panel with citations
   - Evidence panel (collapsible)
3. **Right Drawer (Dev Mode)**:
   - Trace information
   - Latency metrics
   - Token usage
   - Verification details

#### Answer Display
- Concise answer text
- Citations with links to evidence
- Confidence indicator (High/Medium/Low)
- Verification badge
- Evidence thumbnails

## Component Hierarchy
```
App
├── Header
├── Sidebar
│   ├── CompanySearch
│   ├── FilingSelector
│   └── RecentQueries
├── MainContent
│   ├── ChatInterface
│   │   ├── ChatInput
│   │   └── ChatMessages
│   └── AnswerPanel
│       ├── AnswerText
│       ├── Citations
│       ├── ConfidenceIndicator
│       └── VerificationBadge
└── DevDrawer
    ├── TraceView
    └── Metrics
```
