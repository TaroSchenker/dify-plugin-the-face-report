# The Face Report — Dify Tool Plugin

Official Dify Tool Plugin for [The Face Report](https://thefacereport.com/), providing structured eyewear frame recommendations, hairstyle guides, proportion reasoning, and aggregate face-shape distribution statistics for beauty, optical, and styling AI agents.

## Features

- **Get Face Shape Style Guide (`get_face_shape_styles`)**: Look up curated eyewear frame shapes, hairstyles, what to avoid, proportion reasoning, and guide links for any of the six standard face shapes (`oval`, `round`, `square`, `heart`, `diamond`, `oblong`).
- **Get Face Shape Distribution Stats (`get_face_shape_stats`)**: Retrieve aggregate face-shape distribution percentages and sample counts across 2,000,000+ anonymised analyses from The Face Report.

## Setup & Requirements

- **Credentials**: None required. Both tools use The Face Report's free, public, read-only REST API (`https://thefacereport.com/developers`).
- **Network**: Outbound HTTPS access to `thefacereport.com` only.

## Usage in Dify

1. Install **The Face Report** from the Dify Marketplace.
2. Add **Get Face Shape Style Guide** or **Get Face Shape Distribution Stats** to any Dify Agent, Chatflow, or Workflow.
3. Pass a face shape (`oval`, `round`, `square`, `heart`, `diamond`, or `oblong`) to retrieve structured JSON and plain-text recommendations.

## Links & Contact

- Website: https://thefacereport.com/
- API Documentation: https://thefacereport.com/developers
- Privacy Policy: https://thefacereport.com/privacy
- Source Repository: https://github.com/TaroSchenker/dify-plugin-the-face-report
- Contact: contact@thefacereport.com
