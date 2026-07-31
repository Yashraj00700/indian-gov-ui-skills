# UX4G government service pattern catalogue

Extracted from `doc.ux4g.gov.in/web/llms/patterns/` (78 pattern documents) on 30 Jul 2026.

**9 families · 78 patterns · 209 documented screen states.**

Each source document also carries full HTML, React JSX and Angular template markup
for every state. Fetch the document when you need the markup:

```
https://doc.ux4g.gov.in/web/llms/patterns/<file>
```

## Identity & Access

9 patterns

### Identity & Access / Aadhaar Authentication

Aadhaar-based authentication selection patterns for government services identity verification.

`identity-access-aadhaar-authentication.md` · 937 KB
· layouts: Column, Full Screen, Card

**11 documented states:**

- Face Authentication
- Enter OTP - Active Timer
- Enter OTP Code - Aadhaar Verification
- Success - Authentication
- Error - Authentication Failed
- Account Locked
- Operator-Assisted Authentication
- Session Expiring - Warning
- Session Expiring Soon - Critical
- Session Ended
- Verify with Aadhaar - Number Entry

### Identity & Access / OTP Verification

OTP verification patterns for secure identity confirmation in government services.

`identity-access-otp-verification.md` · 837 KB
· layouts: Column, Full Screen, Card

**11 documented states:**

- Reset Password - Mobile Number
- Reset Password - OTP Entry
- Reset Password - Create New Password
- Success - Password Reset
- Account Recovery - Email
- OTP Entry - Active Timer
- OTP Expired - Resend Available
- Error - Incorrect OTP (Attempt 1)
- Error - Incorrect OTP (Last Attempt)
- Locked - Too Many Attempts
- Success - Verified

### Identity & Access / Sign In

Sign-in patterns for government services with mobile OTP, username/password, and Aadhaar-based authentication options.

`identity-access-sign-in.md` · 753 KB
· layouts: Column, Full Screen, Card

**11 documented states:**

- Reset Password - Mobile Number
- Reset Password - OTP Entry
- Reset Password - Create New Password
- Success - Password Reset
- Account Recovery - Email
- Warning - Mobile Number
- Error - Username Not Found
- OTP Entry - Active Timer
- Sign In with Aadhaar
- Success - Signed In
- Error - Unregistered Mobile Number

### Identity & Access / Sign Up

Sign-up and registration patterns for government services with citizen onboarding flows.

`identity-access-sign-up.md` · 735 KB
· layouts: Column, Full Screen, Card

**10 documented states:**

- Reset Password - Mobile Number
- Reset Password - OTP Entry
- Reset Password - Create New Password
- Success - Password Reset
- Account Recovery - Email
- Create Account - Mobile Number
- Verify Mobile - OTP Entry
- Complete Profile
- Password Setup
- Success - Account Created

### Identity & Access / Auth Pattern

Authentication error and lockout flows for secure digital access to government services. Includes OTP error states, attempt counters, account lockout, auto unlock, and suspicious activity detection across Column, Fullscreen, and Card layouts.

`identity-access-auth-pattern.md` · 213 KB
· layouts: Column Layout, Fullscreen Layout, Card Layout

**6 documented states:**

- OTP Verification (Error)
- First Attempt (Error)
- Final Attempt (Critical Error)
- Locked
- Auto Unlock
- Suspicious Activity

### Identity & Access / Forgot Password

Forgot password and account recovery patterns for government services.

`identity-access-forgot-password.md` · 543 KB
· layouts: Column, Full Screen, Card

**5 documented states:**

- Reset Password - Mobile Number
- Enter OTP - Active Timer
- Create New Password
- Success - Password Reset
- Account Recovery - Email

### Identity & Access / Reset Password

Reset Password patterns.

`identity-access-reset-password.md` · 35 KB
· layouts: Column, Full Screen, Card

**3 documented states:**

- Card
- Column
- Full Screen

### Identity & Access / Session Timeout

Session timeout modal patterns showing expiring, expiring soon, and session ended states with countdown timers and progress indicators.

`identity-access-session-timeout.md` · 39 KB
· layouts: Session Timeout

**3 documented states:**

- Your Session is Expiring
- Your Session is Expiring Soon
- Session Ended

### Identity & Access / Operator-Assisted Verification

Operator-assisted Aadhaar verification flow where a certified VLE operator conducts authentication on behalf of the citizen.

`identity-access-operator-assisted-verification.md` · 114 KB
· layouts: Column, Full Screen, Card

**1 documented states:**

- Operator-Assisted Authentication

## Consent & Declaration

6 patterns

### Consent & Declaration / Consent History

Consent history patterns showing audit trail data, timeline views, and scrollable card layouts for reviewing past consents.

`consent-declaration-consent-history.md` · 123 KB
· layouts: Consent Audit Trail, Consent History - Full Screen, Consent History - Card

**3 documented states:**

- C A R D_1 — Consent History - Card
- F U L L S C R E E N_1 — Consent Audit Trail
- F U L L S C R E E N_2 — Consent History - Full Screen

### Consent & Declaration / Consent Required

Consent Required patterns for government services including full-screen and card-style consent capture layouts with data usage tables.

`consent-declaration-consent-required.md` · 127 KB
· layouts: Consent Required - Full Screen, Consent Validation, Consent Card Layout

**3 documented states:**

- C A R D_1 — Consent Card Layout
- F U L L S C R E E N_1 — Consent Required - Full Screen
- F U L L S C R E E N_2 — Consent Validation

### Consent & Declaration / Data Sharing Consent

Data sharing consent patterns for inter-agency data sharing with partner details and consent management.

`consent-declaration-data-sharing-consent.md` · 79 KB
· layouts: Data Sharing Consent - Full Screen, Data Sharing Consent - Card

**2 documented states:**

- C A R D_1 — Data Sharing Consent - Card
- F U L L S C R E E N_1 — Data Sharing Consent - Full Screen

### Consent & Declaration / Declaration

Declaration patterns for government service submission, including scroll-to-accept declaration boxes, attestation checkboxes, and full-screen and card-style layouts.

`consent-declaration-declaration.md` · 87 KB
· layouts: Declaration Before Submission - Card

**2 documented states:**

- C A R D_1 — Declaration Before Submission - Card
- F U L L S C R E E N_1 — Declaration Before Submission - Full Screen

### Consent & Declaration / Manage Data Sharing Consents

Manage data sharing consents patterns for viewing and controlling active data sharing agreements across departments.

`consent-declaration-manage-data-sharing-consents.md` · 78 KB
· layouts: Manage Data Sharing Consents - Card

**2 documented states:**

- C A R D_1 — Manage Data Sharing Consents - Card
- F U L L S C R E E N_1 — Manage Data Sharing Consents - Full Screen

### Consent & Declaration / Withdraw Consent

Withdraw consent confirmation modal pattern for revoking data sharing permissions.

`consent-declaration-withdraw-consent.md` · 4 KB
· layouts: Withdraw Consent

**1 documented states:**

- Withdraw Consent?

## Application & Submission

6 patterns

### Application & Submission / Check Eligibility

Eligibility check wizard that guides users through quick questions to determine if they qualify for a service before starting the full application.

`application-submission-check-eligibility.md` · 1520 KB
· layouts: Column, Full Screen, Card

**9 documented states:**

- Eligibility Check - Start Screen
- Step 1 - Residency Status
- Step 2 - Household Income
- Step 3 - Household Head
- Step 4 - Aadhaar Verification
- Step 5 - Previous Application
- Eligibility Result - Eligible
- Eligibility Result - Not Eligible
- Eligibility Result - May Be Eligible

### Application & Submission / Government Form

Government form with validation patterns including auto-save, inline errors, steppers, various input types (text, select, radio, checkbox, slider, toggle).

`application-submission-government-form.md` · 766 KB
· layouts: Desktop, Desktop Workspace, Card

**7 documented states:**

- Form - Default State
- Form - Inline Error
- Form - Multi-field Error
- Form - Success
- Form - Inline Validation Error
- Form - Submission Error
- Form - Submission Success

### Application & Submission / Save & Resume

Save draft and resume later pattern with draft status banners, skeleton loading states, and mobile-optimized resume actions.

`application-submission-save-resume.md` · 851 KB
· layouts: Full Screen, Card

**7 documented states:**

- Draft Status Banner - Landing
- Resume Application Screen
- Incomplete Application Resume
- In-Form Auto-save Confirmation
- In-Form Draft Expiry Warning
- Unsaved Changes Modal
- Discard Draft Confirmation Modal

### Application & Submission / Journey Progress

Journey progress indicator showing multi-step application flow with completed, active, and upcoming steps in a column layout with sidebar context.

`application-submission-journey-progress.md` · 546 KB
· layouts: Column, Full Screen, Card

**5 documented states:**

- Journey Progress Indicator - Default
- Journey Progress Indicator - Resume from Step 3
- Journey Progress Indicator - Error State
- Journey Progress - Resume from Step 3
- Journey Progress - Error State

### Application & Submission / Document Upload

Document scan and upload flow with checklist, progress tracking, file requirements guidance, and DigiLocker integration support.

`application-submission-document-upload.md` · 726 KB
· layouts: Desktop Workspace, Full Screen, Card

**4 documented states:**

- Document Checklist
- Upload In Progress
- AI Verification Warning
- All Documents Uploaded

### Application & Submission / Submission Acknowledgement

Success and acknowledgement screens with reference numbers, next-steps timeline, notification confirmations, and action buttons.

`application-submission-submission-acknowledgement.md` · 288 KB
· layouts: Full Screen, Card

**3 documented states:**

- Application Submitted Successfully
- Submission Error - Retry
- Application Queued for Processing

## Status & Tracking

4 patterns

### Status Tracker / Application Tracker

Track application status with SLA progress bars, vertical journey timelines, action required alerts, and rejection feedback screens.

`status-tracker-application-tracker.md` · 47 KB
· layouts: Full Screen, Card, Column

**1 documented states:**

- Application Tracker - Under Review

### Status Tracker / Grievance Tracker

Grievance tracking with SLA progress, detail cards, escalation paths, and journey timeline.

`status-tracker-grievance-tracker.md` · 41 KB
· layouts: Full Screen, Card, Column

**1 documented states:**

- Grievance Tracker - Overview with Escalation

### Status Tracker / Inspection & Test Slot

Status Tracker patterns for government services including application status tracking with timeline, grievance tracking with escalation paths, and inspection/test slot scheduling.

`status-tracker-inspection-test-slot.md` · 86 KB
· layouts: Full Screen, Card, Column

**1 documented states:**

- Inspection & Test Slot - Schedule & Select

### Status Tracker / Introduction

Status Tracker patterns for government services including application status tracking with timeline, grievance tracking with escalation paths, and inspection/test slot scheduling.

`status-tracker-introduction.md` · 10 KB
· layouts: Full Screen

**1 documented states:**

- Full Screen

## Payment & Transactions

7 patterns

### Payment & Transactions / Pending Tasks

Dashboard pending tasks view with overdue alerts, filter chips, expandable result list items, and action buttons.

`payment-transactions-pending-tasks.md` · 19 KB
· layouts: Pending Tasks, No Pending Tasks

**2 documented states:**

- No Pending Tasks
- Pending Tasks Dashboard

### Payment & Transactions / Fee Waived

Fee waiver confirmation for eligible applicants showing original fee breakdown with waiver applied.

`payment-transactions-fee-waived.md` · 27 KB
· layouts: Full Screen, Fee Waived

**1 documented states:**

- Fee Waived

### Payment & Transactions / Payment Confirmation

Payment confirmation summary with fee breakdown table, stepper progress, and secure gateway info.

`payment-transactions-payment-confirmation.md` · 28 KB
· layouts: Full Screen, Card

**1 documented states:**

- Payment Confirmation Summary

### Payment & Transactions / Payment Failed

Error state with failure reason, attempted amount, and retry options including alternate payment methods.

`payment-transactions-payment-failed.md` · 27 KB
· layouts: Full Screen, Card

**1 documented states:**

- Payment Failed

### Payment & Transactions / Payment Method

Payment method selection with UPI, Net Banking, Card, and CSC Centre options.

`payment-transactions-payment-method.md` · 39 KB
· layouts: Full Screen, Card

**1 documented states:**

- Choose Payment Method

### Payment & Transactions / Payment Redirect

Full-screen payment gateway redirect/hand-off modal shown while payment is being processed.

`payment-transactions-payment-redirect.md` · 5 KB
· layouts: Redirecting

**1 documented states:**

- Redirecting to Payment Gateway

### Payment & Transactions / Payment Successful

Success confirmation with transaction details, receipt download, and next-step actions.

`payment-transactions-payment-successful.md` · 26 KB
· layouts: Full Screen, Card

**1 documented states:**

- Payment Successful

## Search & Discovery

12 patterns

### Search & Discovery / Appointment Confirmed

Success screen showing confirmed appointment with booking reference and next-step instructions.

`search-discovery-appointment-confirmed.md` · 21 KB
· layouts: Column, FullScreen, Card

**1 documented states:**

- Appointment Confirmed - Full Page

### Search & Discovery / Booking Confirmation

Review booking details including advocate, date, time, and fees before confirming the appointment.

`search-discovery-booking-confirmation.md` · 21 KB
· layouts: Column, FullScreen, Card

**1 documented states:**

- Booking Confirmation - Full Page

### Search & Discovery / Consultation Slot Booking

Browse and filter advocates with consultation fees, experience, languages, and bookable slots.

`search-discovery-consultation-slot-booking.md` · 41 KB
· layouts: Full Screen, Column, Card

**1 documented states:**

- Consultation Slot Booking - Full Page

### Search & Discovery / Global Service Discovery Results

Comprehensive search results across government departments with faceted filters and service cards.

`search-discovery-global-service-discovery-results.md` · 332 KB
· layouts: Desktop Workspace, FullScreen, Column

**1 documented states:**

- Global Service Discovery Results - Full Page

### Search & Discovery / Global Service Discovery

Cross-departmental service discovery with category cards, featured services, recommendations, and an interactive quiz.

`search-discovery-global-service-discovery.md` · 167 KB
· layouts: Full Screen, Desktop Workspace, Column

**1 documented states:**

- Global Service Discovery - Full Page

### Search & Discovery / Reschedule Booking

Request reschedule interface with calendar picker and reason for rescheduling.

`search-discovery-reschedule-booking.md` · 79 KB
· layouts: Column, FullScreen, Card

**1 documented states:**

- Reschedule Booking - Full Page

### Search & Discovery / Search Autocomplete

Smart search with autocomplete suggestions, popular searches, and curated categories.

`search-discovery-search-autocomplete.md` · 143 KB
· layouts: Full Screen, Column, Desktop Workspace

**1 documented states:**

- Search Autocomplete - Full Page

### Search & Discovery / Search Browse

Browse and discover government services with intelligent search, topic-based discovery, and featured schemes.

`search-discovery-search-browse.md` · 133 KB
· layouts: Full Screen, Column, Desktop Workspace

**1 documented states:**

- Search & Browse - Full Page

### Search & Discovery / Search No Results

Empty state for search with no matching results, offering suggestions and alternative paths.

`search-discovery-search-no-results.md` · 108 KB
· layouts: Full Screen, Column, Desktop Workspace

**1 documented states:**

- Search No Results - Full Page

### Search & Discovery / Search Results

Filterable search results with comprehensive faceted navigation for government services.

`search-discovery-search-results.md` · 247 KB
· layouts: Desktop Workspace, FullScreen, Column

**1 documented states:**

- Search Results

### Search & Discovery / Service Detail

Detailed service information page with tabbed navigation, document checklist, and application steps.

`search-discovery-service-detail.md` · 112 KB
· layouts: Full Screen, Column, Desktop Workspace

**1 documented states:**

- Service Detail - Full Page

### Search & Discovery / Time Slot Selection

Weekly calendar view for selecting available consultation time slots with visual availability indicators.

`search-discovery-time-slot-selection.md` · 142 KB
· layouts: Full Screen, Column, Card

**1 documented states:**

- Time Slot Selection - Full Page

## Dashboard & My Applications

5 patterns

### Dashboard & My Applications / Profile & Preferences

Profile and preferences management including Aadhaar-linked information, personal details, linked accounts, notification toggles, and account deletion.

`dashboard-my-applications-profile-preferences.md` · 57 KB
· layouts: Profile & Preferences

**2 documented states:**

- Introduction
- Profile & Preferences

### Dashboard & My Applications / Batch Actions

Batch actions pattern for selecting multiple applications and performing bulk operations like download and track together.

`dashboard-my-applications-batch-actions.md` · 108 KB
· layouts: Full Screen, Desktop Workspace

**1 documented states:**

- Batch Actions - My Applications

### Dashboard & My Applications / Dashboard Overview

Dashboard overview pattern for citizen applications including statistics cards, filter chips, and application result lists.

`dashboard-my-applications-dashboard-overview.md` · 39 KB
· layouts: Full Screen, Desktop Workspace

**1 documented states:**

- Dashboard - My Applications

### Dashboard & My Applications / Empty State

Empty state pattern for when a citizen has no active applications, featuring a call-to-action and popular service suggestions.

`dashboard-my-applications-empty-state.md` · 26 KB
· layouts: Full Screen, Card

**1 documented states:**

- Empty State - No Active Applications

### Dashboard & My Applications / Search & Filter

Search and filter pattern for citizen applications with a search bar and filtered result list.

`dashboard-my-applications-search-filter.md` · 102 KB
· layouts: Full Screen, Desktop Workspace

**1 documented states:**

- Search - My Applications

## Notifications

4 patterns

### Notifications / Reminder Alerts

Reminder alert patterns for government services including info, success, warning, and error severity levels with timed expiry notifications and action prompts.

`notifications-reminder-alerts.md` · 13 KB
· layouts: ReminderAlertInfo, ReminderAlertSuccess, ReminderAlertWarning, ReminderAlertError, ReminderAlertExpired

**5 documented states:**

- Error Reminder Alert
- Expired Reminder Alert
- Info Reminder Alert
- Success Reminder Alert
- Warning Reminder Alert

### Notifications / SMS & Email Notifications

SMS and Email notification patterns for government services including submission confirmation, action required, and status update email templates.

`notifications-sms-email-notifications.md` · 59 KB
· layouts: Email Submission Confirmation, Email Action Required, Email Status Update

**3 documented states:**

- Action Required Email
- Status Update Email
- Submission Confirmation Email

### Notifications / Notification Centre

Notification Centre patterns for government services including right-side and left-side drawers with grouped notification items and empty state.

`notifications-notification-centre.md` · 27 KB
· layouts: Notification Centre Drawer, Notification Centre Empty

**2 documented states:**

- Notification Centre Drawer
- Notification Centre - Empty State

### Notifications / Notification Channels

Notification channel preferences for government service portals including channel toggles, frequency settings, per-service fine-tuning, mandatory notifications, WhatsApp opt-in, and subscription management.

`notifications-notification-channels.md` · 117 KB
· layouts: Notification Preferences, Notification Status Update

**2 documented states:**

- Notification Preferences
- Status Update

## Feedback & Communication

25 patterns

### Feedback & Communication / Contact and Support

Contact and support patterns for government services.

`feedback-communication-contact-and-support.md` · 688 KB
· layouts: Full Screen, Card

**6 documented states:**

- Help Centre
- How do I track my application?
- Still need help?
- Live Chat Support
- File a complaint
- Find your nearest Service Centre

### Feedback & Communication / Inline Feedback and Status Communication

Inline feedback and status communication patterns for government services.

`feedback-communication-inline-feedback-and-status-communication.md` · 529 KB
· layouts: Full Screen, Card

**6 documented states:**

- Enter your Annual Income
- Enter your Mobile Number
- Identity Verification
- Category Details
- Note to Citizen
- Verifying your Income Certificate document

### Feedback & Communication / Language Switcher

Language switcher patterns for government services.

`feedback-communication-language-switcher.md` · 261 KB
· layouts: Full Screen, Card

**3 documented states:**

- Choose your interface language
- Apply for Income Certificate
- This page is not yet available in Tamil

### Feedback & Communication / Service Completion and Feedback

Service completion and user feedback patterns for government services.

`feedback-communication-service-completion-and-feedback.md` · 317 KB
· layouts: Full Screen, Card

**3 documented states:**

- Service Completed
- Rate your experience
- Feedback submitted

### Feedback & Communication / Contact Channels

Multi-channel contact support options with phone, chat, email, and walk-in centre cards.

`feedback-communication-contact-channels.md` · 51 KB
· layouts: Contact Channels

**2 documented states:**

- Contact Channels
- Introduction

### Feedback & Communication / FAQ Article

FAQ article page with breadcrumb navigation and accordion-style answers.

`feedback-communication-faq-article.md` · 66 KB
· layouts: FAQ Article

**2 documented states:**

- FAQ Article
- Introduction

### Feedback & Communication / Feedback Submitted

Feedback submission success confirmation with reference number and next steps.

`feedback-communication-feedback-submitted.md` · 16 KB
· layouts: Feedback Submitted

**2 documented states:**

- Feedback Submitted
- Introduction

### Feedback & Communication / File Complaint

File a complaint form with category selection, description, and optional file upload.

`feedback-communication-file-complaint.md` · 52 KB
· layouts: File Complaint

**2 documented states:**

- File Complaint
- Introduction

### Feedback & Communication / Find Service Centre

Locate nearby government service centres with map view and contact details.

`feedback-communication-find-service-centre.md` · 47 KB
· layouts: Find Service Centre

**2 documented states:**

- Find Service Centre
- Introduction

### Feedback & Communication / Form Annual Income

Form input patterns for entering annual income with validation feedback

`feedback-communication-form-annual-income.md` · 11 KB
· layouts: Form Annual Income

**2 documented states:**

- Annual Income Input - Success State
- Introduction

### Feedback & Communication / Form Category Details

Category selection form with dropdown, file upload, and validation alerts

`feedback-communication-form-category-details.md` · 24 KB
· layouts: Form Category Details

**2 documented states:**

- Category Details - Dropdown with Upload
- Introduction

### Feedback & Communication / Form Identity Verification

Aadhaar-based identity verification with input formatting and helper feedback

`feedback-communication-form-identity-verification.md` · 11 KB
· layouts: Form Identity Verification

**2 documented states:**

- Identity Verification - Aadhaar Input
- Introduction

### Feedback & Communication / Form Mobile Verification

Mobile number verification form with input validation feedback

`feedback-communication-form-mobile-verification.md` · 11 KB
· layouts: Form Mobile Verification

**2 documented states:**

- Mobile Number - Error State
- Introduction

### Feedback & Communication / Help Centre

Search and browse help articles with accordion-based categories and support options.

`feedback-communication-help-centre.md` · 70 KB
· layouts: Help Centre

**2 documented states:**

- Help Centre
- Introduction

### Feedback & Communication / Language Context

Contextual language suggestion alert informing users of available regional language content.

`feedback-communication-language-context.md` · 43 KB
· layouts: Language Context

**2 documented states:**

- Introduction
- Language Context

### Feedback & Communication / Live Chat Conversation

Live chat conversation interface with message bubbles, timestamps, and quick reply options.

`feedback-communication-live-chat-conversation.md` · 49 KB
· layouts: Live Chat Conversation

**2 documented states:**

- Introduction
- Live Chat Conversation

### Feedback & Communication / Live Chat Init

Live chat initiation card with queue availability status and action buttons.

`feedback-communication-live-chat-init.md` · 45 KB
· layouts: Live Chat Init

**2 documented states:**

- Introduction
- Live Chat Init

### Feedback & Communication / Note to Citizen

Officer note display pattern with alert banner and action button

`feedback-communication-note-to-citizen.md` · 11 KB
· layouts: Note to Citizen

**2 documented states:**

- Introduction
- Note to Citizen - Officer Alert

### Feedback & Communication / Page Not Available

Content unavailability notice with language feedback options and navigation alternatives.

`feedback-communication-page-not-available.md` · 44 KB
· layouts: Page Not Available

**2 documented states:**

- Introduction
- Page Not Available

### Feedback & Communication / Rate Experience Chips

Quick experience rating using emotion chips with smiley icons for fast feedback.

`feedback-communication-rate-experience-chips.md` · 46 KB
· layouts: Rate Experience Chips

**2 documented states:**

- Introduction
- Rate Experience Chips

### Feedback & Communication / Rate Experience

Rate your service experience with a 5-star rating scale and optional detailed feedback.

`feedback-communication-rate-experience.md` · 44 KB
· layouts: Rate Experience

**2 documented states:**

- Introduction
- Rate Experience

### Feedback & Communication / Service Completed

Service completion confirmation with appointment summary and feedback prompt.

`feedback-communication-service-completed.md` · 47 KB
· layouts: Service Completed

**2 documented states:**

- Introduction
- Service Completed

### Feedback & Communication / Verifying Document

Document verification progress with real-time timeline tracking and status updates.

`feedback-communication-verifying-document.md` · 25 KB
· layouts: Verifying Document

**2 documented states:**

- Introduction
- Verifying Document

### Feedback & Communication / Still Need Help

Escalation pattern shown after FAQs have not resolved the citizen issue. Lists all available support channels (Phone, Live Chat, Email, Walk-in Centre) with primary action buttons and a "File a complaint" fallback.

`feedback-communication-still-need-help.md` · 48 KB
· layouts: Full Screen

**1 documented states:**

- Still need help?

### Feedback & Communication / Track Application

Help-centre pattern that explains how to track an application, with a category accordion for related FAQs (rejection, document uploads, certificates, officer contact).

`feedback-communication-track-application.md` · 62 KB
· layouts: Full Screen

**1 documented states:**

- How do I track my application?
