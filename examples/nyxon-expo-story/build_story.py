import re, sys
root = "/Users/emad/Documents/GitHub/video-edit"
tpl = open(f"{root}/tools/story.template.html").read()
svg = open(f"{root}/videos/nyxon-expo-story/assets/brand/nyxon-logo-dark-mode.svg").read()
inner = re.search(r'<svg[^>]*>(.*)</svg>', svg, re.S).group(1)
inner = inner.replace('<g fill="#F3F0E8" fill-rule="evenodd">', '<g id="nyx-glyphs" fill="#F3F0E8" fill-rule="evenodd">', 1)
logo = f'<svg id="logo-svg" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1139 249.75" role="img" aria-label="nyxon">{inner}</svg>'
open(f"{root}/videos/nyxon-expo-story/index.html", "w").write(tpl.replace("{{LOGO_SVG}}", logo))
print("built")
