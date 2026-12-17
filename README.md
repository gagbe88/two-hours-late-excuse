# Two Hours Late, One Perfect Excuse

A tiny Python script that keeps six candidate texts for the boss after oversleeping two hours, scores them on humor, relatability and originality, and writes the winner to `entry.txt`. This repo is my entry for the make.fun contest `u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3`.

[![make.fun contest](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![contest rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/gagbe88/two-hours-late-excuse/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![contest reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/gagbe88/two-hours-late-excuse/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

## Run

```bash
python3 main.py
```

The script drops any candidate that breaks the under 25 word limit or the 180 character limit, then writes the best one to `/output/entry.txt`, falling back to `output/entry.txt` when the first path is not writable.
