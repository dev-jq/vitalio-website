import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = lambda w, s: ImageFont.truetype(f'/tmp/g/inter-{w}.ttf', s)
NAVY, RED, MUTED = (21, 28, 44), (177, 46, 72), (70, 78, 96)
SS = 2  # supersampling

def screen(src):
    im = Image.open(src).convert('RGB')
    # usuń pusty pas nad wyszukiwarką (2x: wiersze 205-300)
    top, bot = im.crop((0, 0, im.width, 205)), im.crop((0, 300, im.width, im.height))
    out = Image.new('RGB', (im.width, top.height + bot.height)); out.paste(top, (0, 0)); out.paste(bot, (0, top.height))
    return out

def make(lang, shot, out_path, l1, l2, sub, url):
    W, H = 1200 * SS, 630 * SS
    bg = Image.new('RGB', (W, H), (238, 241, 247))
    d = ImageDraw.Draw(bg)
    # miękkie różowe koła w tle (jak na grafice z FB)
    glow = Image.new('L', (W, H), 0); g = ImageDraw.Draw(glow)
    g.ellipse((-260 * SS, 430 * SS, 260 * SS, 950 * SS), fill=110); g.ellipse((1000 * SS, -260 * SS, 1460 * SS, 200 * SS), fill=90)
    glow = glow.filter(ImageFilter.GaussianBlur(60 * SS))
    bg.paste(Image.new('RGB', (W, H), (246, 226, 231)), (0, 0), glow)
    d = ImageDraw.Draw(bg)
    # logo z kafelkiem
    logo = Image.open('/home/claude/vitalio-website/src/assets/img/logo-256.png').convert('RGBA').resize((96 * SS, 96 * SS), Image.LANCZOS)
    x0, y0 = 72 * SS, 48 * SS
    bg.paste(logo, (x0, y0), logo)
    d.text((x0 + 116 * SS, y0 + 48 * SS), 'Vitalio', font=F(800, 58 * SS), fill=NAVY, anchor='lm')
    d.text((x0, 244 * SS), l1, font=F(800, 66 * SS), fill=NAVY, anchor='ls')
    d.text((x0, 322 * SS), l2, font=F(800, 66 * SS), fill=RED, anchor='ls')
    d.text((x0, 382 * SS), sub, font=F(400, 30 * SS), fill=MUTED, anchor='ls')
    d.text((x0, 480 * SS), url, font=F(700, 34 * SS), fill=NAVY, anchor='ls')
    d.rounded_rectangle((x0, 500 * SS, x0 + 170 * SS, 506 * SS), radius=3 * SS, fill=RED)
    d.text((x0, 568 * SS), 'Twoje zdrowie. Twoje dane.' if lang == 'pl' else 'Your health. Your data.', font=F(400, 26 * SS), fill=NAVY, anchor='ls')
    # telefon
    pw, ph = 272 * SS, 560 * SS
    px, py = 850 * SS, 35 * SS
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((px + 6 * SS, py + 16 * SS, px + pw + 6 * SS, py + ph + 16 * SS), radius=44 * SS, fill=120)
    bg.paste(Image.new('RGB', (W, H), (150, 156, 170)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18 * SS)))
    d = ImageDraw.Draw(bg)
    d.rounded_rectangle((px, py, px + pw, py + ph), radius=44 * SS, fill=(30, 32, 38))
    d.rounded_rectangle((px + 3 * SS, py + 3 * SS, px + pw - 3 * SS, py + ph - 3 * SS), radius=41 * SS, outline=(120, 124, 134), width=2 * SS)
    b = 11 * SS
    sx, sy, sw, shh = px + b, py + b, pw - 2 * b, ph - 2 * b
    scr = screen(shot)
    scale = sw / scr.width
    scr = scr.resize((sw, int(scr.height * scale)), Image.LANCZOS).crop((0, 0, sw, shh - 30 * SS))
    assert scr.height >= shh - 30 * SS - 2, scr.height
    screen_img = Image.new('RGB', (sw, shh), (245, 246, 250)); screen_img.paste(scr, (0, 30 * SS))
    m = Image.new('L', (sw, shh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, sw, shh), radius=34 * SS, fill=255)
    bg.paste(screen_img, (sx, sy), m)
    d.ellipse((px + pw // 2 - 7 * SS, sy + 9 * SS, px + pw // 2 + 7 * SS, sy + 23 * SS), fill=(25, 27, 32))
    bg.resize((1200, 630), Image.LANCZOS).save(out_path, optimize=False)

make('pl', '/tmp/g/og-shot-pl.png', sys.argv[1] + '/og-start.png', 'Poznaj Vitalio', 'krok po kroku', 'Samouczek: 30 krótkich poradników', 'vitalio-app.com/start')
make('en', '/tmp/g/og-shot-en.png', sys.argv[1] + '/og-start-en.png', 'Get to know Vitalio', 'step by step', 'Tutorial: 30 short guides', 'vitalio-app.com/en/start')
print('ok')
