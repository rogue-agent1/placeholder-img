#!/usr/bin/env python3
"""placeholder_img - Generate placeholder image URLs and HTML img tags."""
import sys

SERVICES = {
    'placehold': lambda w,h,t,bg,fg: f"https://placehold.co/{w}x{h}/{bg}/{fg}?text={t.replace(' ','+')}",
    'picsum': lambda w,h,t,bg,fg: f"https://picsum.photos/{w}/{h}",
    'dummyimage': lambda w,h,t,bg,fg: f"https://dummyimage.com/{w}x{h}/{bg}/{fg}&text={t.replace(' ','+')}",
}

def main():
    args = sys.argv[1:]
    if not args or '-h' in args:
        print("Usage: placeholder_img.py WxH [--text TEXT] [--bg COLOR] [--fg COLOR] [--service NAME] [--html] [--count N]")
        print(f"Services: {', '.join(SERVICES)}"); return
    dims = args[0].split('x')
    w, h = int(dims[0]), int(dims[1]) if len(dims)>1 else int(dims[0])
    text = args[args.index('--text')+1] if '--text' in args else f'{w}x{h}'
    bg = args[args.index('--bg')+1] if '--bg' in args else 'cccccc'
    fg = args[args.index('--fg')+1] if '--fg' in args else '333333'
    svc = args[args.index('--service')+1] if '--service' in args else 'placehold'
    html = '--html' in args
    count = int(args[args.index('--count')+1]) if '--count' in args else 1
    gen = SERVICES.get(svc, SERVICES['placehold'])
    for i in range(count):
        url = gen(w, h, text, bg, fg)
        if svc == 'picsum' and count > 1: url += f'?random={i}'
        if html:
            print(f'<img src="{url}" width="{w}" height="{h}" alt="{text}">')
        else:
            print(url)

if __name__ == '__main__': main()
