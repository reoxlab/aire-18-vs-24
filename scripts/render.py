"""Composición vertical a 30 cuadros por segundo. Ejecutar desde la raíz."""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from functools import lru_cache
import numpy as np
import subprocess,hashlib
from modelo import simular

slug='aire-18-vs-24'
tema=['epica','ambiente','pulso'][int(hashlib.md5(slug.encode()).hexdigest(),16)%3]
audio=Path.home()/f'musica-reoxlab/reoxlab-tema-{tema}-45s-norm.wav'
oro,vino,fondo,claro,gris='#CCA757','#80001E','#131315','#FFF9EF','#C3C8D0'
col=['#5CDEFF','#FFCC70']
casos=[simular(a) for a in (18,24)]
a,b=[r[2] for r in casos]
cruce=a['hasta24_s']
logo=Image.open('logo-reoxlab-v2.png').convert('RGB').resize((148,148),1)
fuente=Path.home()/'.fonts/Montserrat-Variable.ttf'

@lru_cache(None)
def font(n,w):
    """Devuelve fuente de n píxeles y peso w, con alternativa si falta Montserrat."""
    if not fuente.exists():
        return ImageFont.truetype('DejaVuSans-Bold.ttf' if w>600 else 'DejaVuSans.ttf',n)
    f=ImageFont.truetype(str(fuente),n)
    f.set_variation_by_axes([w])
    return f

@lru_cache(1024)
def rotulo(s,n,c,w,lim):
    """Rasteriza s en color c, tamaño n y peso w. Devuelve RGBA ajustado al ancho lim en píxeles."""
    while font(n,w).getlength(s)>lim:
        n-=1
    f=font(n,w)
    im=Image.new('RGBA',(int(f.getlength(s))+20,n*2))
    ImageDraw.Draw(im).text((im.width//2,n),s,font=f,fill=c,anchor='mm')
    return im

def texto(im,x,y,s,n,c=claro,w=700,lim=960):
    """Centra s en (x,y) con tamaño n, color c, peso w y ancho máximo lim en píxeles. Modifica im sin retorno."""
    r=rotulo(s,n,c,w,lim)
    im.paste(r,(x-r.width//2,y-r.height//2),r)

def tono(T):
    """Interpola la temperatura media T en °C y devuelve RGB común a ambos cuartos."""
    return tuple(int(np.interp(T,[18,24,28,32],v)) for v in [(24,49,214,228),(92,168,147,83),(188,191,80,47)])

@lru_cache(100)
def planta(T):
    """Dibuja una planta esquemática a temperatura media T en °C. Devuelve imagen RGB sin chorros."""
    im=Image.new('RGB',(436,540),tono(T))
    d=ImageDraw.Draw(im,'RGBA')
    for y in range(0,540,45):
        d.line((0,y,436,y),fill='#ffffff27',width=2)
        for x in range((y//45%2)*95,436,190):
            d.line((x,y,x,y+45),fill='#00000022',width=2)
    d.rectangle((5,5,430,534),outline='#F7ECDD',width=11)
    d.rectangle((417,136,436,299),fill='#B6ECFF',outline='#365466',width=4)
    d.rounded_rectangle((105,226,335,510),25,'#24192A45')
    d.rounded_rectangle((119,236,321,509),18,'#312C35')
    d.rounded_rectangle((128,242,312,496),15,'#EADAC7')
    d.rounded_rectangle((150,252,290,312),16,'#FFFAEE')
    d.ellipse((188,259,251,325),fill='#422D2D')
    d.ellipse((195,274,244,326),fill='#CC8860')
    d.rounded_rectangle((161,319,279,406),34,'#684945')
    d.rounded_rectangle((123,348,317,494),12,'#344356')
    d.rounded_rectangle((121,337,319,370),9,'#93A7AD')
    for x in range(145,310,26):
        d.line((x,380,x,479),fill='#ffffff26',width=3)
    d.rounded_rectangle((42,242,107,313),9,'#694F40')
    d.ellipse((50,251,98,299),fill='#F7D89D')
    d.ellipse((63,264,85,286),fill='#FFF8DC')
    for x,y in [(52,431),(74,466),(42,474),(79,438),(59,452)]:
        d.ellipse((x-17,y-21,x+17,y+21),fill='#286251',outline='#6C9D74',width=3)
    d.rounded_rectangle((102,17,334,85),14,'#343037')
    d.rounded_rectangle((102,14,334,74),12,'#FAF7EF')
    d.rounded_rectangle((121,52,315,67),6,'#313F50')
    return im

def cuarto(im,j,i,t):
    """Añade a im el caso j en el segundo físico i y tiempo de vídeo t en segundos. Sin retorno. Las ondas solo indican marcha."""
    temp,on,_=casos[j]
    x=292+496*j
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((x-232,400,x+232,1110),30,'#23242A',outline=col[j],width=3)
    texto(im,x,446,f'Ajuste de {18+6*j} °C',42,col[j])
    im.paste(planta(round(float(temp[i]),1)),(x-218,492))
    d=ImageDraw.Draw(im,'RGBA')
    if on[i]:
        for k in range(7):
            u=(t*1.12+k/7)%1
            y=572+u*172
            r=73+u*95
            d.arc((x-r,y-67,x+r,y+32),20,160,fill=(148,243,255,int(248*(1-u**2))),width=10)
        d.ellipse((x+76,520,x+90,534),fill='#00BBC6')
    estado='EN MARCHA' if on[i] else 'EN PAUSA'
    if t>=36:
        estado='AL MINUTO 45 · '+('ACTIVO' if on[i] else 'PAUSA')
    texto(im,x,1070,estado,32,claro,750,408)

def grafica(im,i):
    """Traza en im las dos series hasta i segundos en ejes fijos. Sin retorno. El trazo discontinuo revela la coincidencia."""
    d=ImageDraw.Draw(im)
    texto(im,270,1162,'Temperatura media',34)
    texto(im,815,1162,f'{i//60:02d} min {i%60:02d} s',34,oro)
    for T in [32,28,24,20,18]:
        y=1225+(32-T)*20
        d.line((164,y,927,y),'#46464E',2)
        texto(im,95,y,f'{T} °C',27,gris,550)
    for m in [0,10,20,30,40]:
        texto(im,164+17*m,1550,f'{m} min',25,gris,550)
    for j,(temp,_,_) in enumerate(casos):
        pts=[(164+k*17/60,1225+(32-temp[k])*20) for k in [*range(0,i,5),i]]
        if j==0:
            d.line(pts,col[j],12)
        else:
            for k in range(0,len(pts)-1,16):
                d.line(pts[k:k+9],col[j],7)
        x,y=pts[-1]
        r=14-5*j
        d.ellipse((x-r,y-r,x+r,y+r),fill=col[j])
    if i>=cruce:
        d.ellipse((508,1368,542,1402),outline=claro,width=4)

def cuadro(k,portada=False):
    """Devuelve fotograma RGB k a 30 Hz. Si portada es verdadero sustituye el titular por la pregunta."""
    t=k/30
    im=Image.new('RGB',(1080,1920),vino if t>=42 else fondo)
    d=ImageDraw.Draw(im)
    if t>=42:
        texto(im,540,818,'¡Suscríbete!',119,oro,850)
        texto(im,540,986,'Ciencia y tecnología sin humo',53)
        texto(im,540,1140,'@reoxlab',66,oro)
        return im
    im.paste(logo,(40,0))
    texto(im,363,74,'REOX LAB',57,oro,850)
    d.rounded_rectangle((62,143,464,204),30,vino)
    texto(im,263,173,'Simulado con Python',30)
    for x in range(640,964):
        d.line((x,151,x,168),tono(18+14*(x-640)/323))
    for x,s in [(640,'18 °C'),(779,'24 °C'),(964,'32 °C')]:
        texto(im,x,193,s,24,gris)
    i=int(np.interp(t,[0,3,10,20,24,30,36],[0,60,300,1190,1220,1800,2700]))
    for j in range(2):
        cuarto(im,j,i,t)
    grafica(im,i)
    if t<3 or portada:
        h,l='¿18° enfría más rápido que 24°?','Se mide cuánto tarda en llegar a 24 °C.'
    elif t<6.5:
        h,l='Se parte de 32 °C','Mismo cuarto y mismo aire acondicionado.'
    elif t<10:
        h,l='¿Qué se mide?','La temperatura media del cuarto.'
    elif t<15:
        h,l='Solo cambia el ajuste','El compresor trabaja a potencia fija.'
    elif t<20:
        h,l='Las curvas coinciden','En ambos cuartos se extrae el mismo calor.'
    elif t<24:
        h,l='¿Cuándo se apaga?','Al alcanzar la temperatura de ajuste.'
        d.rounded_rectangle((50,1128,949,1590),24,'#22232A')
        codigo=Path('scripts/modelo.py').read_text().split('    for i in range(n):\n')[1].splitlines()[:6]
        for n,line in enumerate(codigo):
            d.text((82,1150+n*60),line[8:],font=ImageFont.truetype('DejaVuSansMono.ttf',41),fill=oro if n<4 else claro)
    elif t<27:
        h,l='¿Y después de 24 °C?','Se observa cuándo se detiene cada equipo.'
    elif t<31:
        h,l='Un compresor se detiene','El de la izquierda sigue enfriando.'
    elif t<36:
        h,l='El calor vuelve a entrar','Al subir un grado, el compresor se reactiva.'
    else:
        d.rounded_rectangle((48,1128,946,1580),26,'#24252B')
        if t<38:
            h,l='No enfría más rápido','Ambos cuartos llegan a 24 °C en'
            valor,pie=f'{cruce//60} min {cruce%60} s','Equipo convencional de potencia fija'
        elif t<40:
            h,l='A 18 °C trabaja más','Tiempo adicional de marcha por noche'
            valor,pie=f"+{a['marcha8h_min']-b['marcha8h_min']:.1f} min".replace('.',','),'Se simulan ocho horas por noche.'
        else:
            h,l='¿Cuánto cuesta de más?','Con el ajuste de 18 °C, en treinta noches'
            valor,pie=f"+{a['MXN_mes']-b['MXN_mes']:.2f} MXN".replace('.',','),'Tarifa 1 de CFE · sin impuestos'
        texto(im,497,1305,valor,102,oro,850,845)
        texto(im,497,1455,pie,36,claro,550,840)
    texto(im,540,275,h,70,claro,820)
    texto(im,540,351,l,39,gris,550)
    return im

if __name__=='__main__':
    cuadro(900,True).save(slug+'-portada.png')
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-', '-i',str(audio),'-t','45','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',slug+'-9x16-v100.mp4'],stdin=subprocess.PIPE)
    for k in range(1350):
        p.stdin.write(cuadro(k).tobytes())
    p.stdin.close()
    raise SystemExit(p.wait())
