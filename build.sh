#!/bin/bash

python3 build_page.py \
    --template page_template.html \
    --items content_verses.md \
    --image OurHeavenlyFamily.png \
    --title "Family Time" \
    --interval .25 \
    --output family_time.html

