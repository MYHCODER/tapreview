# TapReview

A static, mobile-first tool for finding a business and generating a Google review URL to copy into NFC-writing tools. Use a Google Place ID directly or look up a business with Google Places. Write the resulting link to a tag using your NFC-writing app.

## Run locally

From the repository directory, run `python3 -m http.server --bind 127.0.0.1 8000` and open `http://localhost:8000`. For iPhone use, deploy the static files over HTTPS and use Safari’s Add to Home Screen action.

## Google Maps

Search requires your own browser key with billing, Maps JavaScript API, and Places API (New). Apply both website and API restrictions and set quotas. The browser stores the key locally and sends the key and search requests to Google. Use a browser key dedicated to this app. [Google Maps key security guidance](https://developers.google.com/maps/api-security-best-practices)

Recent links store up to ten Place IDs in the browser. Tap **Clear** under **Recent** to delete them. Use **Remove saved key** in settings to delete the key. The app displays Google-provided names and addresses during the current session.

Use **Advanced** to generate a link from a Place ID directly. This works without a key. Opening the resulting link takes you to Google.

Hosts that enable Google Places should publish deployment-specific terms of use and a privacy policy and follow Google’s Maps content and attribution rules. [Maps JavaScript API policies](https://developers.google.com/maps/documentation/javascript/policies)

The app generates review links and copies them to your clipboard; writing an actual NFC tag requires a compatible external tool. The optional NFC Tools shortcut requires a locally configured shortcut. Google services and NFC behavior require real-device testing.

`debug.html` displays local browser diagnostics. Redact the origin, path, and browser information before sharing diagnostic output. Run `python3 tests/check_static.py` with Python and Node.js to validate the static files.

See `README.txt` for the icon update history.

## Development and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). This project’s source and bundled assets are available under the [MIT License](LICENSE). No affiliation with Apple, Google, Microsoft, or other vendors is implied.
