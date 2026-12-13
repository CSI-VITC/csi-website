# CSI VIT Chennai — Official Website

The official website of the **Computer Society of India (CSI), VIT Chennai Student Chapter**. This project is designed to provide students with information about the chapter, its team, technical initiatives, events, projects, gallery, and contact details through a responsive and interactive web experience.

The website combines a clean visual identity with lightweight animations, interactive elements, and a custom WebCrawler Spider experience.

---

## 1. Project Overview

The CSI VIT Chennai website serves as the chapter's digital presence, showcasing:

- CSI VIT Chennai and its activities.
- Student coordinators and core team members.
- Technical projects and initiatives.
- Events, workshops, and announcements.
- Event gallery and highlights.
- Contact information and communication channels.

The website is built using standard web technologies, keeping it lightweight, accessible, and easy to maintain.

## 2. Technology Stack

| Category | Technologies |
|---|---|
| Structure | HTML5 |
| Styling | CSS3 |
| Functionality | JavaScript (Vanilla JS) |
| Animations | CSS Animations, JavaScript |
| Audio | Web Audio API |
| Icons | SVG / Icon Assets |
| Version Control | Git and GitHub |
| Hosting | GitHub Pages |

No heavy frontend framework is required. The website uses a modular structure with shared styles and scripts for consistent behaviour across pages.

## 3. Project Structure

```text
csi-website/
│
├── index.html
├── about.html
├── team.html
├── events.html
├── projects.html
├── gallery.html
├── contact.html
├── 404.html
│
├── assets/
│   ├── css/
│   │   ├── style.css
│   │   ├── interactions.css
│   │   └── ...
│   │
│   ├── js/
│   │   ├── script.js
│   │   ├── interactions.js
│   │   ├── csi-crawler-init.js
│   │   └── ...
│   │
│   ├── images/
│   ├── icons/
│   └── ...
│
└── README.md
```

*Note: The structure above represents the main project files. Additional assets and page-specific files may be present in the repository.*

## 4. Website Pages

| Page | Description |
|---|---|
| Home | Introduction to CSI VIT Chennai, highlights, and interactive elements. |
| About | Information about the chapter, its objectives, and activities. |
| Team | Profiles of student coordinators and chapter members. |
| Events | Events, workshops, and technical activities. |
| Projects | Technical projects and initiatives undertaken by the chapter. |
| Gallery | Photographs and highlights from chapter activities. |
| Contact | Contact information and communication options. |
| 404 | Custom page for unavailable or incorrect URLs. |

## 5. WebCrawler Spider

The website features a custom animated WebCrawler Spider that adds an interactive visual element to the browsing experience.

### Features

- Animated spider/crawler integrated into the website.
- Pointer-following behaviour for interactive movement.
- Shared initialization across supported pages.
- Responsive movement speeds for desktop and mobile devices.
- Position persistence between page navigation within the browsing session.
- Reduced-motion support for accessibility.

The crawler is initialized through:

```text
assets/js/csi-crawler-init.js
```

The original crawler implementation is retained, while the initialization layer manages its behaviour across the website.

## 6. Shared Interaction Layer

The website uses shared CSS and JavaScript files to maintain consistent interactive behaviour across pages.

### `assets/css/interactions.css`

Responsible for:

- Shared interaction styles.
- Responsive layout enhancements.
- Hover and transition effects.
- Sound-toggle styling.
- Reduced-motion accessibility rules.

### `assets/js/interactions.js`

Responsible for:

- Shared interaction behaviour.
- Optional sound effects.
- Sound preference management.
- Interactive feedback on selected elements.

### Sound Effects

- Sound effects are optional.
- Audio is disabled by default.
- Users can enable or disable sounds using the sound toggle.
- User preferences are retained using browser local storage.
- Audio feedback is generated using the Web Audio API.

No sound is played automatically on page load.

## 7. Responsive Design

The website is designed to work across:

- Desktop computers.
- Laptops.
- Tablets.
- Mobile phones.

Responsive improvements include:

- Flexible layouts and grids.
- Mobile-friendly navigation and spacing.
- Responsive team and content sections.
- Adjusted animation behaviour for smaller screens.
- Improved readability and touch interaction.

The website also respects the user's reduced-motion preference wherever supported.

## 8. Running the Website Locally

Since this is a static website, no backend installation is required.

### Option 1 — Open Directly

1. Clone the repository.
2. Navigate to the project folder.
3. Open `index.html` in a browser.

### Option 2 — VS Code Live Server

1. Open the project folder in Visual Studio Code.
2. Install the Live Server extension.
3. Right-click `index.html`.
4. Select **Open with Live Server**.

The website will open in your default browser.

## 9. Deployment — GitHub Pages

The website can be hosted using GitHub Pages.

### Branch-Based Deployment

1. Open the repository on GitHub.
2. Navigate to **Settings → Pages**.
3. Under Build and deployment, select **Deploy from a branch**.
4. Select the `main` branch.
5. Select the `/ (root)` folder.
6. Save the configuration.

### GitHub Actions Deployment

If the repository uses GitHub Actions:

1. Open the repository's **Actions** tab.
2. Check the Pages deployment workflow.
3. Ensure the workflow completes successfully.
4. Open **Settings → Pages** to verify the published website URL.

After successful deployment, changes pushed to the configured source branch or workflow trigger will update the website.

## 10. Development Workflow

Contributors should follow the repository's agreed Git workflow.

```bash
# Clone the repository
git clone https://github.com/CSI-VITC/csi-website.git

# Navigate into the project
cd csi-website

# Switch to the development branch, if available
git switch develop

# Create a feature branch
git switch -c feature/your-feature-name
```

After making changes:

```bash
git add .
git commit -m "Describe your changes"
git push origin feature/your-feature-name
```

Create a Pull Request to merge the changes into the appropriate branch.

### Commit Message Examples

```text
feat: add responsive team section
fix: improve mobile navigation
style: refine homepage animations
docs: update README
perf: optimize crawler animation
```

## 11. Before Deployment

Check the following before merging or publishing changes:

- [ ] All website pages load correctly.
- [ ] Navigation links work across pages.
- [ ] Images and other assets load correctly.
- [ ] Website layout is responsive on mobile.
- [ ] Animations run smoothly.
- [ ] WebCrawler Spider works as expected.
- [ ] Sound effects remain disabled by default.
- [ ] Sound toggle works correctly.
- [ ] Reduced-motion preferences are respected.
- [ ] Contact links and forms work correctly.
- [ ] No broken links or console errors remain.
- [ ] GitHub Pages deployment completes successfully.

## 12. Maintenance and Future Improvements

Potential areas for future development include:

- Further performance optimization.
- Improved accessibility and keyboard navigation.
- Enhanced team profile interactions and social links.
- Additional event and project updates.
- Improved gallery organization.
- Further mobile usability refinements.
- Search engine optimization.
- Content management improvements.

Features should be tested across desktop and mobile devices before being merged into the main branch.

## 13. Contribution

Contributions from CSI VIT Chennai members are welcome.

Before submitting changes:

1. Follow the agreed project workflow.
2. Keep code readable and maintainable.
3. Avoid unnecessary dependencies.
4. Test changes across supported screen sizes.
5. Ensure existing functionality is not broken.
6. Submit a Pull Request for review.

---

## CSI VIT Chennai

**Computer Society of India — VIT Chennai Student Chapter**

Official Repository:  
https://github.com/CSI-VITC/csi-website

Website:  
https://csi-vitc.github.io/csi-website/

