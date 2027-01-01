#!/bin/sh
# Builds index.html from head.html + the Tables page sample data (_data.js) + app.js
cd "$(dirname "$0")" && { cat head.html _data.js app.js; printf '</script></body></html>\n'; } > index.html
