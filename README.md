## Fast Lane Integration for Homeassistant

Adds a sensor with the current price, in shekels, of the
[Fast Lane](https://fastlane.co.il/) (הנתיב המהיר) to Tel Aviv. The price is read
from the website every minute.

The website describes the price as an estimate: the final price is set after the
ride's data is analyzed.

#### Installation
1. Copy `custom_components/fastlane` to the `custom_components` directory of your
   Home Assistant configuration, or add this repository to HACS as a custom
   repository of type "Integration" and download it.
2. Restart Home Assistant.
3. Go to **Settings → Devices & services → Add integration** and pick **Fast Lane**.

If the website can't be reached or the price can't be found in it, the sensor
becomes unavailable until the next successful update.

#### Development
```shell
pip install pytest aiohttp beautifulsoup4
pytest tests
```
