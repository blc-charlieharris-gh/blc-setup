import sys, json, pathlib
sys.path.insert(0, '/Users/charlotteharris/.claude/skills/ih-video-ads'); import vidkit
CL = '/Users/charlotteharris/code/BLC/videos-for-charlotte/Client footage - all clips/'
MC = '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-masterclass-videos/clips/'
SRC = {
 'hdiary': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-gasworx-it-s-nice-look-06920d53.mp4',
 'h20': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-gasworx-if-we-had-lot-ebbe7a1d.mp4',
 'hexp': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-gasworx-i-do-want-expand-33c78589.mp4',
 'hpoint': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-gasworx-there-will-be-point-cc9b521d.mp4',
 'hrep': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-gas-worx-i-really-wanna-have-3ed46fd5.mp4',
 'hharv': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-harvard-renewables-best-leads-218067ff.mp4',
 'hhq': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-unnamed-we-ve-installed-around-3196d1be.mp4',
 'hsoph': '/Users/charlotteharris/code/BLC/videos-for-charlotte/hub-footage/review-ljp-plumbing-yeah-all-really-good-a856d6ec.mp4',
'sophie_full': MC+'sophie_full.mp4', 'sophie_hire': MC+'sophie_hire.mp4', 'hq_700': MC+'hq_700.mp4',
 'gtry': CL+'Gas Worx - Try it out and trust the process.mp4', 'w609': CL+'Webinar 6 Oct - 09 Ready to quote not just a name and number.mp4',
 'bcare': CL+'Brad - We take care of everything up until the survey.mp4', 'y10': CL+'YouTube - 10 Get the process in place before you hire.mp4',
 'y08': CL+'YouTube - 08 Hiring a sales rep for the wrong reasons.mp4', 'b150': CL+'Brad - We have worked with over 150 installers.mp4',
 'w607': CL+'Webinar 6 Oct - 07 Call every lead in under five minutes.mp4', 'w601': CL+'Webinar 6 Oct - 01 More demand wont be shared equally.mp4',
 'g20': CL+'Gas Worx - 20 leads and only me and one admin to call them.mp4', 'gconf': CL+'Gas Worx - First time in a long time I feel confident (starts at end).mp4',
 'y04': CL+'YouTube - 04 Warm Homes Loan is live.mp4', 'y05': CL+'YouTube - 05 Customer cant pay 14k up front.mp4',
 'w602': CL+'Webinar 6 Oct - 02 The loan scheme opens a whole new market.mp4', 'gerr': CL+'Gas Worx - Leads were erratic then dropped off a cliff.mp4',
 'gwarm': CL+'Gas Worx - Booked and pre-screened leads are warmer.mp4', 'gqual': CL+'Gas Worx - You pay more per lead but the quality is better.mp4',
 'gheli': CL+'Gas Worx - Get yourself that helicopter.mp4',
 'hvL': '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-surveys-videos/clips/L.mp4', 'hvM': '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-surveys-videos/clips/M.mp4',
 'sexp': MC+'stuart_expand.mp4', 'gtry2': CL+'Gas Worx - Try it out and trust the process.mp4',
 'gI': '/Users/charlotteharris/code/BLC/videos-for-charlotte/webinar-surveys-videos/clips/I.mp4', 'g45': CL+'Gas Worx - Four or five surveys this week, could be 15 grand jobs.mp4',
 'srep': MC+'stuart_salesrep_long.mp4', 'w605': CL+'Webinar 6 Oct - 05 More leads wont fix a leaky bucket.mp4'}
# Clips get moved between folders while the Hub upload is sorted: find each by name if its old path is gone.
import glob as _g, os as _o
_ROOTS = ['/Users/charlotteharris/code/BLC/videos-for-charlotte/Footage to upload 22 Nov/', '/Users/charlotteharris/code/BLC/videos-for-charlotte/',
          '/Users/charlotteharris/code/BLC/youtubevideos/_work/brad/pretrim/', '/Users/charlotteharris/code/BLC/youtubevideos/_work/brad/superseded/']
for _k, _p in list(SRC.items()):
    if not _o.path.exists(_p):
        _n = _o.path.basename(_p)
        for _r in _ROOTS:
            _hit = _g.glob(_r + '**/' + _g.escape(_n), recursive=True)
            if _hit: SRC[_k] = _hit[0]; break

if __name__ == '__main__':
    out = json.load(open('words.json')) if pathlib.Path('words.json').exists() else {}
    for k, p in SRC.items():
        if k in out: continue
        out[k] = vidkit.words(p); print(k, len(out[k]), flush=True)
    json.dump(out, open('words.json', 'w'))
