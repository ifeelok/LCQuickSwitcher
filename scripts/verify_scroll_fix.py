#!/usr/bin/env python3
"""Regression guard for issue #1: scrolling the app list must not trigger app switches."""
import pathlib
import sys

src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")

checks = [
    ("custom scroll view subclass", "@interface LCPanelScrollView : UIScrollView"),
    ("cancel touches for UIControl", "- (BOOL)touchesShouldCancelInContentView:(UIView *)view"),
    ("both scroll views use subclass", src.count("[[LCPanelScrollView alloc] init]") == 2),
    ("no delayed-touches disabled in panel", "delaysContentTouches = NO" not in src),
    ("cell begin tracking", "- (BOOL)beginTrackingWithTouch:(UITouch *)touch withEvent:(nullable UIEvent *)event"),
    ("cell continue tracking", "- (BOOL)continueTrackingWithTouch:(UITouch *)touch withEvent:(nullable UIEvent *)event"),
    ("cell end tracking", "- (void)endTrackingWithTouch:(nullable UITouch *)touch withEvent:(nullable UIEvent *)event"),
    ("cell cancel tracking", "- (void)cancelTrackingWithEvent:(nullable UIEvent *)event"),
    ("drag threshold", "fabs(dx) > 8.0 || fabs(dy) > 8.0"),
]

failed = []
for label, condition in checks:
    ok = condition if isinstance(condition, bool) else (condition in src)
    if not ok:
        failed.append(label)

if failed:
    print("FAIL: scroll/tap regression guard missing: " + ", ".join(failed), file=sys.stderr)
    sys.exit(1)

print("PASS: scroll/tap regression guard (issue #1)")
