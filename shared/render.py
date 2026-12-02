import sys, json, subprocess, threading, http.server, functools, os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/cat')
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8766),functools.partial(http.server.SimpleHTTPRequestHandler,directory='.',))
srv.RequestHandlerClass.log_message=lambda *a:None
threading.Thread(target=srv.serve_forever,daemon=True).start()
mode=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--force-color-profile=srgb'])
    pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.on('console', lambda m: print('console:',m.text))
    pg.on('pageerror', lambda e: print('PAGEERROR',e))
    pg.goto('http://127.0.0.1:8766/film.html'); pg.wait_for_function('window.READY===true',timeout=30000)
    if mode=='stills':
        for t in sys.argv[2:]:
            pg.evaluate(f'draw({t})'); pg.screenshot(path=f'stills/t{float(t):06.2f}.jpg',type='jpeg',quality=90)
    elif mode=='sfx':
        print(json.dumps(pg.evaluate('sfxTimes()')))
        json.dump(pg.evaluate('sfxTimes()'),open('audio/sfx_times.json','w'))
    elif mode=='video':
        tl=json.load(open('timeline.json')); total=tl['total']; fps=30; n=int(total*fps)
        out='film_silent.tmp.mp4'
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f'draw({i/fps})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
            if i%300==0: print('frame',i,'/',n,flush=True)
        ff.stdin.close(); rc=ff.wait()
        if rc==0: os.replace(out,'film_silent.mp4'); print('done')
    b.close()
srv.shutdown()
