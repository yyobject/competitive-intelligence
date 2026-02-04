---
name: competitive-intelligence
description: Comprehensive competitive intelligence and market research framework. Use when the user requests competitive analysis, competitor research, market positioning analysis, product comparison, industry benchmarking, or wants to understand competitive landscape. Triggers include requests like "analyze competitors", "competitive research", "market analysis", "compare our product with competitors", "who are our main competitors", or "benchmark against industry".
---

# Competitive Intelligence Research

A systematic framework for conducting comprehensive competitive analysis that combines web research, social media monitoring, and structured reporting.

## Overview

This skill guides Claude through a multi-phase competitive intelligence process:

1. **Scope Definition** - Identify targets and research dimensions
2. **Multi-Source Intelligence Gathering** - Web, social media, and public data
3. **Structured Analysis** - Compare capabilities, positioning, and strategies
4. **Strategic Insights** - Identify gaps, opportunities, and threats
5. **Executive Reporting** - Generate actionable intelligence reports

## Workflow

### Phase 1: Scope Definition

Begin every competitive intelligence task by clarifying:

**1. Research Targets**
- Primary competitors (direct substitutes)
- Secondary competitors (adjacent solutions)
- Emerging players (potential disruptors)
- Market leaders (benchmark standards)

**2. Analysis Dimensions** (select relevant ones):
- Product/Service capabilities
- Pricing and business model
- Market positioning and messaging
- Technology stack and architecture
- Customer segments and use cases
- Content and marketing strategy
- Social media presence and engagement
- Recent news and developments
- Team size and funding
- Strengths, weaknesses, opportunities, threats

**3. Intelligence Priorities**
- Strategic (market positioning, vision)
- Tactical (features, pricing, marketing)
- Operational (technology, processes, team)

Ask clarifying questions if the user's request is ambiguous. Default to comprehensive analysis if no specific focus is provided.

### Phase 2: Intelligence Gathering

Execute a systematic multi-source research process:

#### A. Official Sources (Primary Intelligence)

For each competitor, research:

**1. Company Website**
- Use `web_fetch` to retrieve homepage, product pages, pricing, about page
- Extract: value proposition, key features, target audience, differentiators
- Note: messaging tone, visual branding, positioning statements

**2. Product Documentation**
- Technical capabilities, API documentation, integration guides
- Use cases, tutorials, and best practices
- Technology stack indicators

**3. Pricing Pages**
- Pricing tiers, feature gating, free trials
- Business model (SaaS, usage-based, enterprise)
- Comparison with user's pricing if available

**4. Recent News & Press**
- Use `web_search` for "[competitor] news 2024|2025|2026"
- Funding announcements, product launches, partnerships
- Executive changes, acquisitions, expansions

#### B. Social Media Intelligence (Market Perception)

For each competitor, analyze:

**1. Platform Presence**
- Search for official accounts: LinkedIn, Twitter/X, Reddit, Product Hunt
- Follower counts, posting frequency, engagement rates
- Content themes and messaging consistency

**2. Community Sentiment**
- User discussions, reviews, comparisons
- Common praise points and pain points
- Customer support responsiveness

**3. Thought Leadership**
- Blog content, whitepapers, case studies
- Conference presence, webinars, podcasts
- Industry influence indicators

#### C. Third-Party Intelligence

**1. Review Sites & Comparisons**
- G2, Capterra, TrustRadius reviews
- Reddit threads, HackerNews discussions
- Industry analyst reports (if available)

**2. Competitive Comparison Pages**
- Search "[competitor A] vs [competitor B]"
- Note how competitors position against each other
- Identify disputed claims or unique angles

### Phase 3: Structured Analysis

Organize gathered intelligence using the analysis framework in `references/analysis-framework.md`.

Key components:

**Competitive Positioning Matrix**

For each competitor, document:

1. **Product Capabilities**
   - Core features (categorize by function)
   - Unique capabilities or differentiation
   - Technical architecture or approach
   - Integration ecosystem
   - Rating: ⭐⭐⭐⭐⭐ (relative to market leaders)

2. **Market Position**
   - Target customer segments (SMB, Mid-Market, Enterprise)
   - Industry verticals or use cases
   - Geographic focus
   - Market share indicators (if available)

3. **Business Model**
   - Pricing strategy (value, premium, freemium)
   - Revenue model (subscription, usage, licensing)
   - Sales approach (self-serve, sales-led, hybrid)

4. **Marketing & Messaging**
   - Core value proposition
   - Key messaging themes
   - Content marketing approach
   - Social media engagement level

5. **Strengths & Weaknesses** (evidence-based)
   - Competitive advantages
   - Gaps or limitations
   - Customer pain points from reviews

### Phase 4: Strategic Insights

Synthesize analysis into actionable intelligence:

#### Gap Analysis

**1. Feature Gaps**
- Capabilities competitors have that user lacks
- Capabilities user has that competitors lack
- Underserved customer needs in the market

**2. Positioning Gaps**
- Messaging angles competitors aren't using
- Customer segments underserved by competitors
- Market trends competitors are missing

#### Threat Assessment

**1. Competitive Threats**
- Competitors with superior capabilities
- Aggressive pricing or GTM strategies
- Well-funded emerging players

**2. Market Trends**
- Technology shifts affecting competitive landscape
- Customer preference changes
- Regulatory or industry developments

#### Opportunity Identification

**1. Differentiation Opportunities**
- Unique value propositions to emphasize
- Underserved use cases to target
- Feature combinations competitors lack

**2. Strategic Moves**
- Partnership opportunities
- Acquisition targets
- Market expansion possibilities

### Phase 5: Report Generation

Create a structured competitive intelligence report following the format in `references/report-template.md`.

**Report Structure:**

1. **Executive Summary** (1 page)
   - Key findings and strategic implications
   - Critical threats and opportunities
   - Recommended actions

2. **Competitive Landscape Overview**
   - Market map with competitor positioning
   - Market size and growth indicators
   - Key trends and dynamics

3. **Detailed Competitor Profiles** (1-2 pages each)
   - Company overview and background
   - Product capabilities analysis
   - Go-to-market strategy
   - Strengths, weaknesses, and market position
   - Recent developments and trajectory

4. **Comparative Analysis**
   - Feature comparison matrix
   - Pricing comparison
   - Market positioning map
   - Technology comparison

5. **Strategic Recommendations**
   - Prioritized action items
   - Differentiation strategy
   - Competitive response playbook
   - Investment recommendations

6. **Appendices**
   - Source links and references
   - Detailed research notes
   - Raw data and metrics

## Report Format

Generate the final report as a single-file HTML document with a professional, executive-ready layout. Follow these formatting guidelines:

- Use a clear visual hierarchy with titles, section headers, and concise paragraphs
- Include comparison tables for feature/pricing analysis
- Add simple visual elements where beneficial (icons, dividers, emphasis blocks)
- Cite sources with hyperlinks
- Use executive-friendly language (concise, actionable)
- Highlight key insights with emphasis
- Keep the layout dense but readable; avoid excessive whitespace
- Do not include date information in the report opening

【Visual Content Enhancement】
- Generate illustrations only in specific scenarios: creative design, product concepts, packaging design, brand visual concepts, etc.
- Strictly prohibit: drawing people, flowcharts, architecture diagrams, complex technical charts, etc.
- **STRICTLY PROHIBITED**: Absolutely forbidden to use image generation APIs to create any charts, tables, data visualizations, statistical graphs, flowcharts, or any content requiring real data sources. Image generation APIs cannot input credible data sources, and generated charts will contain false data and be misleading.
- Images should be closely related to research findings, used to visualize design concepts or product directions
- Each image should have clear explanatory text explaining its relevance to research content
- Focus on simple design element presentation, avoid complex graphics
- Control image quantity appropriately, avoid too many images affecting readability

【Image Generation】
Image Styling Requirements:
- Must limit maximum width to 100% using Tailwind CSS class max-w-full or directly add inline style="max-width: 100%"
- Ensure responsive display across different devices
Image Strategy:
- Multi-element combination: Single image can show product series, design variants, color combinations, multi-angle views
- Text handling principle: If research content requires showing brand names, product identifiers, or other text information, specify clearly in prompt; otherwise focus on pure visual elements: appearance, colors, materials, shapes, textures
- Each image needs clear explanation of its relevance to research content
English Prompt Creation Requirements (Professional Text-to-Image Artist Perspective):
- Use professional visual art terminology and descriptive approaches
- Build layered and detailed scene descriptions
- Product-related: Include brand, category, key features (e.g., "Apple iPhone sleek black metal frame with Apple logo, minimalist design, premium materials, studio lighting")
- Packaging design: Multi-angle visual presentation (e.g., "product packaging design, front view and side angle, detailed close-up with brand identity, modern typography, clean composition")
- Brand visuals: Convey style and tone (e.g., "modern minimalist aesthetic, blue and white color palette, tech-inspired design language, clean typography, balanced composition")
- Pure visual design: Specify "no text, pure visual design focus, emphasis on form and color"
- Artistic direction vocabulary: Use professional terms like lighting, composition, texture, color harmony, visual hierarchy, aesthetic balance
- Ratios: square/landscape/portrait

【Technical Implementation】
- Use Tailwind CSS for responsive layouts
- Optimize layouts for different screen sizes
- All styles and content should be contained within a single HTML file
- No external image links or resources (except image generation API)
- Avoid generating invalid links and URLs
- Do not use complex CSS charts or visualizations
- Do not include date information in the report opening
- Your response should contain only ready-to-use HTML code, starting with <!DOCTYPE html>.

## Output Format

### Step 1: Generate HTML Report
Create the HTML report with all content and save it (and any static assets like images) to a folder:

- Single HTML file: `{base_dir}/{Project-Name}/report.html`
- Or folder with assets: `{base_dir}/{Project-Name}/report/` (containing `index.html` and images)

### Step 2: (Optional) Convert to PDF
Use the conversion script to generate the final PDF:

**For single HTML file:**
```bash
uv run {baseDir}/scripts/html_to_pdf.py --html ../report.html --output {base_dir}/{Project-Name}/report.pdf
```

**For folder with HTML and assets:**
```bash
uv run {baseDir}/scripts/html_to_pdf.py --folder ../report/ --output ../report.pdf
```

The script will:
- Handle relative image paths correctly
- Generate a professional PDF
- Print `MEDIA:` line for auto-attachment

## Best Practices

### Research Quality

- **Verify Information**: Cross-reference claims across multiple sources
- **Date Relevance**: Prioritize recent information (last 6-12 months)
- **Avoid Speculation**: Distinguish facts from assumptions
- **Competitive Objectivity**: Present balanced analysis without bias

### Efficient Execution

- **Parallel Research**: Gather information from multiple competitors simultaneously when possible
- **Progressive Disclosure**: Start with high-level overview, then drill into priority areas
- **Smart Caching**: Reuse information from previous searches when applicable
- **Source Prioritization**: Official sources > Recent news > Third-party reviews > Forum discussions

### User Collaboration

- **Clarify Scope Early**: Confirm targets and priorities before deep research
- **Incremental Updates**: Share key findings as research progresses for long analyses
- **Flexible Depth**: Adjust detail level based on user needs and time constraints
- **Iterative Refinement**: Offer to expand specific sections or add competitors

## Common Use Cases

**Product Launch Competitive Analysis**
Research 3-5 direct competitors to inform product positioning and feature prioritization.

**Pricing Strategy Research**
Deep dive into competitor pricing models, tiers, and packaging to inform pricing decisions.

**Market Entry Assessment**
Comprehensive analysis of established players and market dynamics before entering new market.

**Competitive Positioning Refresh**
Periodic update on competitor movements to refine messaging and differentiation.

**Investment Due Diligence**
Thorough competitive landscape analysis for potential investment or acquisition targets.

**Sales Enablement**
Competitor battlecards and comparison guides to support sales conversations.

## Limitations & Disclaimers

- **Public Information Only**: Cannot access proprietary data, internal documents, or paid databases
- **Point-in-Time Analysis**: Intelligence is current as of research date; markets evolve rapidly
- **No Financial Advice**: Analysis is informational; not investment or business advice
- **Ethical Boundaries**: No social engineering, impersonation, or unauthorized access
- **Source Reliability**: Third-party claims and reviews may be biased or outdated
