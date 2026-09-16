1. build_page.py

This version:

reads a Markdown file
uses && on a line by itself to separate items
converts each item to HTML using the markdown module
embeds the resulting HTML into the finished page
embeds the image and title as before

Image fit can be manipulated by changing div.top img{ ... object-fit:...}.
The object-fit property in CSS is used to specify how an image or video should be resized to fit its container, allowing you to maintain the aspect ratio or fill the space. Common values include fill, which stretches the content, contain, which fits the content while preserving its aspect ratio, and cover, which fills the container and may crop the content if necessary.

To set the color of unused space in an image use backgrount-color: color;
as shown below:

div.top img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
  background-color: black;


python3 build_page.py \
    --items content.md \
    --image OurHeavenlyFamily.png \
    --title "Family Time" \
    --interval 1d \
    --output family_time.html

valid --interval values are 0, n s, n m, n h, n d


Test content.md file:

This is the first paragraph.

This is the second paragraph with **bold text**.

*This should be italic.*

&&

## A Different Item

This item has a heading.

- One
- Two
- Three

&&
