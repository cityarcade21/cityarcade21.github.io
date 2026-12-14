cd "$1"; while read n k u; do mkdir -p cloth/$n; f=cloth/$n/$(basename "${u//%20/_}"); [ -s "$f" ] || { curl -s --max-time 120 -o "$f" "$u"; sleep 0.3; }; done < "$2"
