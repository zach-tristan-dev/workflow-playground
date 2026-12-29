# Workflow Playground

What happens when a quote arrives twice, a renewal is one day outside the review window or a draft times out? Try all three cases in your browser. The examples use fictional data, stay in memory and send nothing.

**[Try the live demo](https://zach-tristan-dev.github.io/workflow-playground/)** · [Source](index.html) · [Browser tests](check_playground.py) · [More projects](https://github.com/zach-tristan-dev/project-portfolio)

[![Two quotes received, one duplicate ignored and only Q102 left for review](workflow-preview.png)](https://zach-tristan-dev.github.io/workflow-playground/)

## Try it

1. In **Quote review**, leave Q101 selected and click **Receive quote** twice. Q101 should appear only once under **For review**.
2. Click **Record reply**, then **Receive quote** again. The late event is ignored. You should see **No pending drafts**.
3. Choose **Reset examples** to return to the starting state.

| Scenario | Try this | Expected result |
| --- | --- | --- |
| Renewals | Select 22 April, then 23 April. | The decision changes from **Review now** to **Review later**. |
| Draft recovery | Edit the sample request, click **Prepare draft**, then **Retry**. | Your request survives the simulated timeout and appears in the editable draft. |

## Run locally

[Download the project](https://github.com/zach-tristan-dev/workflow-playground/archive/refs/heads/main.zip), unzip it and open `index.html` in a browser. The HTML, styling and behaviour are all in [one file](index.html). Start at `applyEvent()` to see how duplicate quotes and replies are handled.

## Run the tests

The optional [Playwright checks](check_playground.py) use Python 3.11. From the project folder in a virtual environment, run

```sh
python -m pip install -r requirements.txt
python -m playwright install chromium
python check_playground.py
```

Expect a pass at both 375 and 1280 CSS pixels. The checks cover the three scenarios, resetting the examples and horizontal overflow. Use `--chromium PATH` for an existing browser executable or `--preview` to refresh the screenshot.

## Follow the project

[Changes](CHANGELOG.md) · [Test runs](https://github.com/zach-tristan-dev/workflow-playground/actions/workflows/checks.yml) · [Report a bug](https://github.com/zach-tristan-dev/workflow-playground/issues) · [Security reporting](SECURITY.md)

No open-source licence is specified. Please ask the maintainer about reuse.

Built with AI assistance by [Zach Tristan](https://github.com/zach-tristan-dev) · Kyeree Industries
