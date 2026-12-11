# A second seat's separate builds

**Corrected since.** This folder says whips turning against each other crack at about three quarters of full strength. That is true of speeds 1, 2, 4 only. With an odd step (1, 3, 9 and so on) they reach full strength and find the centre exactly, so there is no general trade between strength and aim. See `20-other-speeds` and the front page's list of what broke.

These files are one seat's own programs and results, built apart from the other seat's folders so that the two could be compared. Corrections and things taken back are left in.

Two notes on honesty of record:
- Some rule files quote a fingerprint (SHA256). Those are of the files as first written. Lines that quoted the person who asked were reworded for release, and old folder numbers were replaced, so the released files no longer match those fingerprints.
- Where a program is marked "written out for release from the command that was first run inline", the sums are the same and the output was compared again before release.

To rerun: Python 3 with numpy; run each `.py` in its own folder and compare what it prints with the `-out.txt` or `out.txt` file beside it.
