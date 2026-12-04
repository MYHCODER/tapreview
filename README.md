# TapReview

[![Source checks](https://github.com/MYHCODER/tapreview/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/MYHCODER/tapreview/actions/workflows/checks.yml) · [Releases](https://github.com/MYHCODER/tapreview/releases) · [MIT License](LICENSE)

<img src="icon-192.png" alt="" width="88" align="right">

Generate and copy a direct Google review link for use with an NFC tag. Enter an existing Google Place ID or look up a business with Google Places.

## Run locally

From the repository directory, run:

```sh
python3 -m http.server --bind 127.0.0.1 8000
```

Open [localhost:8000](http://localhost:8000). In **Advanced**, enter a Place ID and select **Generate**. Copy the link into your NFC-writing app as a URL record. On iPhone, a deployment over HTTPS can be added to the Home Screen from Safari.

## Enable business search

Use a dedicated Google Maps browser key with billing, Maps JavaScript API, and Places API (New). Restrict the key to allowed websites and the required APIs, and set quotas. Add the key in **Settings**. The browser saves the key locally and sends it and the search requests to Google. [Google Maps key security guidance](https://developers.google.com/maps/api-security-best-practices)

TapReview stores up to ten recent Place IDs. Tap **Clear** under **Recent** to delete them, or **Remove saved key** in Settings to delete the browser key. Google-provided names and addresses stay in the current session.

If you deploy a site with Places enabled, publish its terms of use and privacy policy and follow Google’s content and attribution rules. [Maps JavaScript API policies](https://developers.google.com/maps/documentation/javascript/policies)

## Checks

Run `python3 tests/check_static.py` with Python and Node.js. Live Places search and NFC writing require a configured Google Cloud project and a compatible device. The optional NFC Tools shortcut also needs a shortcut configured on the device.

`debug.html` displays local browser diagnostics. Redact the origin, path, and browser information before sharing diagnostic output. See [the icon update history](README.txt) for the earlier iPhone icon change.

## Contributing and license

See the [contribution guide](CONTRIBUTING.md) for development and the [security policy](SECURITY.md) for private reporting.

Created by [MYHCODER](https://github.com/MYHCODER). Source and bundled assets are available under the [MIT License](LICENSE).
