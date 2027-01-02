# Centralized Star History

This repository stores star-history data for Enoogo's public repositories.

The scheduled workflow writes only to the data branch. It does not commit to
the main branch and it does not modify the source repositories. Source
repositories display charts from this branch with raw GitHub URLs. New public
repositories are discovered automatically on later runs.

Each tracked repository has three files under data/<repository>/.

- star-history.csv stores UTC observations.
- star-history.svg is the light chart.
- star-history-dark.svg is the dark chart.

The first observation uses the current GitHub star timestamps when available.
It is marked as estimated because stars removed before setup cannot be
recovered. Later observations are measured total counts. A missing day is
shown as a dashed gap.

<!-- star-history-dashboard:start -->

## Repository charts

The charts below read from the data branch. The centralized workflow updates the data branch twice a day in UTC.

<details><summary><a href="https://github.com/Enoogo/aquarius-ai">aquarius-ai</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/aquarius-ai/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/aquarius-ai/star-history.svg" alt="aquarius-ai star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/audio-recorder">audio-recorder</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/audio-recorder/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/audio-recorder/star-history.svg" alt="audio-recorder star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/AutoGLM-Enoogo">AutoGLM-Enoogo</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/AutoGLM-Enoogo/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/AutoGLM-Enoogo/star-history.svg" alt="AutoGLM-Enoogo star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/AutoGLM-XRR">AutoGLM-XRR</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/AutoGLM-XRR/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/AutoGLM-XRR/star-history.svg" alt="AutoGLM-XRR star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/aves">aves</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/aves/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/aves/star-history.svg" alt="aves star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/BaiCiZhanRememberedToExcel">BaiCiZhanRememberedToExcel</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/BaiCiZhanRememberedToExcel/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/BaiCiZhanRememberedToExcel/star-history.svg" alt="BaiCiZhanRememberedToExcel star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/bing-paper-downloader">bing-paper-downloader</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/bing-paper-downloader/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/bing-paper-downloader/star-history.svg" alt="bing-paper-downloader star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/Bouncy-Meme-Generator">Bouncy-Meme-Generator</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Bouncy-Meme-Generator/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Bouncy-Meme-Generator/star-history.svg" alt="Bouncy-Meme-Generator star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/Bouncy-Meme-Generator-Android">Bouncy-Meme-Generator-Android</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Bouncy-Meme-Generator-Android/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Bouncy-Meme-Generator-Android/star-history.svg" alt="Bouncy-Meme-Generator-Android star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/chaoxing-ppt-downloader">chaoxing-ppt-downloader</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/chaoxing-ppt-downloader/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/chaoxing-ppt-downloader/star-history.svg" alt="chaoxing-ppt-downloader star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/deepseek-usage-enhancer">deepseek-usage-enhancer</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/deepseek-usage-enhancer/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/deepseek-usage-enhancer/star-history.svg" alt="deepseek-usage-enhancer star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/douyin-auto-fire">douyin-auto-fire</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/douyin-auto-fire/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/douyin-auto-fire/star-history.svg" alt="douyin-auto-fire star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/douyin-auto-send">douyin-auto-send</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/douyin-auto-send/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/douyin-auto-send/star-history.svg" alt="douyin-auto-send star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/fcitx5-android-bibi-keyboard-scbh">fcitx5-android-bibi-keyboard-scbh</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/fcitx5-android-bibi-keyboard-scbh/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/fcitx5-android-bibi-keyboard-scbh/star-history.svg" alt="fcitx5-android-bibi-keyboard-scbh star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/fcitx5-android-bibi-keyboard-scbh-counter">fcitx5-android-bibi-keyboard-scbh-counter</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/fcitx5-android-bibi-keyboard-scbh-counter/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/fcitx5-android-bibi-keyboard-scbh-counter/star-history.svg" alt="fcitx5-android-bibi-keyboard-scbh-counter star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/FreeChat">FreeChat</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/FreeChat/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/FreeChat/star-history.svg" alt="FreeChat star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/im-not-studying">im-not-studying</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/im-not-studying/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/im-not-studying/star-history.svg" alt="im-not-studying star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/jinan-3d-model">jinan-3d-model</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/jinan-3d-model/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/jinan-3d-model/star-history.svg" alt="jinan-3d-model star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/jingluo-acupoint-study">jingluo-acupoint-study</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/jingluo-acupoint-study/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/jingluo-acupoint-study/star-history.svg" alt="jingluo-acupoint-study star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/kdocs-table-exporter">kdocs-table-exporter</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/kdocs-table-exporter/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/kdocs-table-exporter/star-history.svg" alt="kdocs-table-exporter star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/LandClaim">LandClaim</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/LandClaim/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/LandClaim/star-history.svg" alt="LandClaim star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/lianye">lianye</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/lianye/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/lianye/star-history.svg" alt="lianye star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/material-long">material-long</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-long/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-long/star-history.svg" alt="material-long star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/material-quiz">material-quiz</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-quiz/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-quiz/star-history.svg" alt="material-quiz star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/material-radio">material-radio</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-radio/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-radio/star-history.svg" alt="material-radio star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/material-recorder">material-recorder</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-recorder/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-recorder/star-history.svg" alt="material-recorder star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/material-weather">material-weather</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-weather/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/material-weather/star-history.svg" alt="material-weather star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/mimo-usage-by-key">mimo-usage-by-key</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/mimo-usage-by-key/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/mimo-usage-by-key/star-history.svg" alt="mimo-usage-by-key star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/official-CET-words-to-akpg">official-CET-words-to-akpg</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/official-CET-words-to-akpg/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/official-CET-words-to-akpg/star-history.svg" alt="official-CET-words-to-akpg star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/QR-URL">QR-URL</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/QR-URL/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/QR-URL/star-history.svg" alt="QR-URL star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/Rime-input-counter">Rime-input-counter</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Rime-input-counter/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Rime-input-counter/star-history.svg" alt="Rime-input-counter star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/screen-painter">screen-painter</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/screen-painter/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/screen-painter/star-history.svg" alt="screen-painter star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/SnipDrop">SnipDrop</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/SnipDrop/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/SnipDrop/star-history.svg" alt="SnipDrop star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/submission-logger">submission-logger</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/submission-logger/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/submission-logger/star-history.svg" alt="submission-logger star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/Tapstamp">Tapstamp</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Tapstamp/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Tapstamp/star-history.svg" alt="Tapstamp star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/tmen-opener">tmen-opener</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/tmen-opener/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/tmen-opener/star-history.svg" alt="tmen-opener star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/wechat-expotter">wechat-expotter</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/wechat-expotter/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/wechat-expotter/star-history.svg" alt="wechat-expotter star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/Wechat-miniprogram-scrab">Wechat-miniprogram-scrab</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Wechat-miniprogram-scrab/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/Wechat-miniprogram-scrab/star-history.svg" alt="Wechat-miniprogram-scrab star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/wmc-mobile-layout">wmc-mobile-layout</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/wmc-mobile-layout/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/wmc-mobile-layout/star-history.svg" alt="wmc-mobile-layout star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/workbuddy-artifact-downloader">workbuddy-artifact-downloader</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/workbuddy-artifact-downloader/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/workbuddy-artifact-downloader/star-history.svg" alt="workbuddy-artifact-downloader star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/xkld">xkld</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/xkld/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/xkld/star-history.svg" alt="xkld star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/zhongyao-study-site">zhongyao-study-site</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/zhongyao-study-site/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/zhongyao-study-site/star-history.svg" alt="zhongyao-study-site star history" width="900" loading="lazy"></a>

</details>

<details><summary><a href="https://github.com/Enoogo/zhongzhen">zhongzhen</a></summary>

<a href="https://raw.githubusercontent.com/Enoogo/star-history/data/data/zhongzhen/star-history.svg"><img src="https://raw.githubusercontent.com/Enoogo/star-history/data/data/zhongzhen/star-history.svg" alt="zhongzhen star history" width="900" loading="lazy"></a>

</details>

<!-- star-history-dashboard:end -->
