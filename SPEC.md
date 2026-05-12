# Personal Portfolio Website Specification

## Project Overview
- **Project Name**: Personal Portfolio
- **Type**: Django web application
- **Core Functionality**: A personal portfolio website showcasing skills, projects, and contact information
- **Target Users**: Potential employers, clients, and collaborators

## UI/UX Specification

### Layout Structure
- **Header**: Fixed navigation bar with logo and menu links
- **Hero Section**: Full-width introduction with name, title, and CTA
- **About Section**: Brief bio and profile image placeholder
- **Projects Section**: Grid of project cards with titles, descriptions, and links
- **Skills Section**: Visual display of technical skills
- **Contact Section**: Contact form and social links
- **Footer**: Copyright and quick links

### Responsive Breakpoints
- Mobile: < 768px (single column)
- Tablet: 768px - 1024px (two columns)
- Desktop: > 1024px (full layout)

### Visual Design
- **Color Palette**:
  - Background: `#0d1117` (dark charcoal)
  - Surface: `#161b22` (card backgrounds)
  - Primary: `#58a6ff` (accent blue)
  - Secondary: `#f0883e` (warm orange)
  - Text Primary: `#e6edf3` (off-white)
  - Text Secondary: `#8b949e` (muted gray)
  - Border: `#30363d`

- **Typography**:
  - Headings: "Playfair Display", serif (700 weight)
  - Body: "Source Sans Pro", sans-serif (400, 600 weights)
  - Font sizes: H1: 3rem, H2: 2.25rem, H3: 1.5rem, Body: 1rem

- **Spacing System**:
  - Section padding: 80px vertical
  - Card padding: 24px
  - Element gaps: 16px, 24px, 32px

- **Visual Effects**:
  - Cards: subtle glow on hover (`box-shadow: 0 0 20px rgba(88, 166, 255, 0.15)`)
  - Buttons: smooth scale transform on hover
  - Page elements: fade-in animation on load
  - Smooth scroll behavior

### Components
- **Navigation**: Logo text, menu items (About, Projects, Skills, Contact), hamburger on mobile
- **Project Card**: Image placeholder, title, description, tech tags, links (GitHub, Live)
- **Skill Badge**: Pill-shaped with icon and name
- **Contact Form**: Name, Email, Message fields with validation
- **Social Links**: Icons for GitHub, LinkedIn, Twitter

## Functionality Specification

### Core Features
1. **Homepage** - Single page with all sections
2. **Responsive Navigation** - Smooth scroll to sections
3. **Project Showcase** - Display 3-4 sample projects
4. **Skills Display** - List of technical skills
5. **Contact Form** - Form with Django form validation
6. **Static Content** - About text, hero content via Django templates

### User Interactions
- Click nav links → smooth scroll to section
- Hover project cards → subtle glow effect
- Submit contact form → validation + success message
- Mobile menu toggle → slide-in navigation

### Data Handling
- Static content via Django templates/context
- Contact form uses Django Forms with server-side validation

## Acceptance Criteria
- [ ] Homepage loads without errors
- [ ] All sections visible and properly styled
- [ ] Navigation scrolls to correct sections
- [ ] Project cards display with hover effects
- [ ] Contact form validates input
- [ ] Responsive on mobile/tablet/desktop
- [ ] Color scheme matches specification
- [ ] Fonts load correctly