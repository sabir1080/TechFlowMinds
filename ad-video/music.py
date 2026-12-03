"""Synthesises an original upbeat corporate background track (no samples, no third-party music)."""
import json, numpy as np, wave
SR = 44100; BPM = 112; beat = 60/BPM
tl = json.load(open("build/timeline.json")); T = tl["total"]
n = int(T*SR); t = np.arange(n)/SR
out = np.zeros((n, 2))
def note(f): return 440*2**((f-69)/12)
# I - V - vi - IV in C (midi roots), 2 bars each chord = 8 beats
prog = [[60,64,67,72],[55,59,62,67],[57,60,64,69],[53,57,60,65]]
bar = 4*beat
def env(length, a=.01, r=.3):
    x = np.arange(int(length*SR))/SR
    return np.minimum(1, x/a) * np.exp(-x/r)
def add(sig, start, ch=(1,1), gain=1):
    i = int(start*SR); j = min(n, i+len(sig))
    if i >= n: return
    out[i:j,0] += sig[:j-i]*ch[0]*gain; out[i:j,1] += sig[:j-i]*ch[1]*gain
# pad
for k in range(int(T/(2*bar))+1):
    ch = prog[k % 4]; s = k*2*bar; L = 2*bar
    x = np.arange(int(L*SR))/SR
    e = np.minimum(1, x/.6) * np.minimum(1, (L-x)/.6)
    sig = sum(np.sin(2*np.pi*note(m)*x + .3*np.sin(2*np.pi*.5*x)) + .25*np.sin(2*np.pi*note(m)*2.003*x) for m in ch)
    add(sig*e*.045, s, (1, .9))
    # bass on each beat
    for b in range(8):
        y = np.arange(int(beat*SR))/SR
        bs = np.sin(2*np.pi*note(ch[0]-24)*y) * np.exp(-y/.25)
        add(bs*.16, s + b*beat)
    # pluck arpeggio 8ths
    for q in range(16):
        m = ch[[0,1,2,3,2,1,3,2][q % 8]] + 12
        y = np.arange(int(.4*SR))/SR
        pl = (np.sin(2*np.pi*note(m)*y) + .3*np.sin(2*np.pi*note(m)*3*y)) * np.exp(-y/.12)
        pan = (.6, 1) if q % 2 else (1, .6)
        add(pl*.05, s + q*beat/2, pan)
# drums (start after intro)
rng = np.random.default_rng(7)
for b in range(int(T/beat)):
    st = b*beat
    if st < 1.2 or st > T-2.5: continue
    y = np.arange(int(.25*SR))/SR
    kick = np.sin(2*np.pi*(50 + 90*np.exp(-y*30))*y) * np.exp(-y/.09)
    add(kick*.32, st)
    hat = rng.standard_normal(int(.05*SR)) * np.exp(-np.arange(int(.05*SR))/SR/.012)
    add(hat*.035, st + beat/2, (.8, 1))
    if b % 2 == 1:
        sn = rng.standard_normal(int(.18*SR)) * np.exp(-np.arange(int(.18*SR))/SR/.05)
        add(sn*.07, st)
# whooshes at scene changes
for s in tl["segments"]:
    L = .7; y = np.arange(int(L*SR))/SR
    w = rng.standard_normal(len(y)); w = np.convolve(w, np.ones(30)/30, 'same')
    add(w * np.sin(np.pi*y/L)**2 * .12, s["start"]-.55)
# intro riser + impact
y = np.arange(int(1.2*SR))/SR
add(np.sin(2*np.pi*(200+600*y)*y)*np.minimum(1,y/1.2)*.05, 0)
# fades
fade = np.ones(n); fi = int(.3*SR); fo = int(2.5*SR)
fade[:fi] = np.linspace(0,1,fi); fade[-fo:] = np.linspace(1,0,fo)
out *= fade[:,None]
out /= np.abs(out).max() / .8
with wave.open("build/music.wav","wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out*32767).astype(np.int16).tobytes())
print("music", T)
