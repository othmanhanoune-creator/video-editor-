# ChanglongFlor Studio – original interaction review

This is a separate React/Vite review workspace, not a replacement for the Python application. The six components in `src/original/` are unmodified source files from https://github.com/WatermelonCorp/watermellon-registry (MIT). Source blob SHAs:
- radial-carousel: 02f9e88e435cc1101a366de0ed922a23393aebbc
- expandable-profile-card: d711537d03b7533aa64e079f61e701389e4c23c5
- shuffle-pinned-item: b122c531f09c92aa3ad71738c246a96541e67482
- pin-item: 04ff26b474ebaa2a66c064e3e7f0407bab3ade4e
- share-sheet: 92f87d574f38cc1c6648847860aae99a68fc04bb
- calendar-widget: f059c770f62c92fd5de8e9de5d64ce06b07b3e55

Run `npm install` and `npm run dev` inside this directory, or `npm run build` to create a static review build. The preview uses company-specific sample data, not live accounts. No publishing/upload/transcription takes place here. The carousel uses the exact requested dimensions (250/110/350) and the original expand/rotate/collapse source. The Chinese language preview changes caption thumbnail text; the existing Python backend already configures a Mandarin model in studio/fetch_model.py. Production rendering gets ten additional built-in look presets in studio/templates.py, preserving all previous IDs and values. The previews are schematic style thumbnails, not video render proofs. Integrate and test production UI separately before merging. The upstream ShareSheet simulates progress; its callback is not a social publishing API.
