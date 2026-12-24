# Subject and container review

These four proposals are separate from the approved artwork in apps/. Each folder contains icon.svg and icon.json. The original files remain authoritative pending approval.

- Jiraiya and Kakashi keep their original heads, features and scale. The garments continue behind the lower corners, clipped to the existing face of the tile. The rim covers the crop.
- Mermaido keeps the fluke and its shadow. A distant swell passes behind the tail and a continuous crest masks its base. The blue gradient is anchored in canvas coordinates so the off-canvas extension does not stretch the visible shading.
- Framed keeps the 64 by 40 aperture. Its white guides follow the same rounded corners as the dark recess. The upper inner shadow and lower illuminated edge locate the opening in the housing.
- GrandReveal remains unchanged. The roller overlaps the screen and casts a contact shadow. The pull emerges from its bottom rail. The red clearance around the assembly is intentional.

Run `python3 concepts/Integration/review.py` from icons/ with Pillow and the macOS Swift toolchain. The script renders matching AppKit pairs, checks unchanged canvas bounds and upper image areas, and creates sheets under build/Integration/. The 18-icon previews use the four proposals, 13 original SVGs and the existing Trees Commit Stack concept.

In details.png the original crop appears above the proposal. Named 512 and 1024 px crops compare the original on the left with the proposal on the right. Full-size renders are under build/Integration/build/<App>/{before,icon}/.
