name: Hämta kurser
on:
  schedule:
    - cron: "*/15 13-21 * * 1-5"
  workflow_dispatch:
permissions:
  contents: write
concurrency:
  group: kurser
  cancel-in-progress: false
jobs:
  hamta:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python hamta.py
        env:
          FINNHUB_KEY: ${{ secrets.FINNHUB_KEY }}
      - run: |
          git config user.name "kurs-bot"
          git config user.email "kurs-bot@users.noreply.github.com"
          git add kurser.json
          git commit -m "Nya kurser" || exit 0
          git push
 
