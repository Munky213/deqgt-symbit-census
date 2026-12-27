set -eu
for yr in 1301 1401 1501;do
 range=$yr-$((yr+99))
 curl -fsSL "https://eclipse.gsfc.nasa.gov/SEcat5/SE$range.html" -o "$range.html"
 curl -fsSL "https://www.astropixels.com/ephemeris/phasescat/phases$yr.html" -o "moon$yr.html"
done
sha256sum -c sources.sha256
