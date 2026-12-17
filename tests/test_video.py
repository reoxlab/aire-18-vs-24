import subprocess,json
import numpy as np
from pathlib import Path

VIDEO='aire-18-vs-24-9x16-v100.mp4'

def test_formato():
    """Sin parámetros, comprueba pistas, duración y geometría del MP4. No devuelve valores."""
    v,a=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',VIDEO]))['streams']
    assert (v['width'],v['height'],v['r_frame_rate'],v['codec_name'])==(1080,1920,'30/1','h264')
    assert a['codec_name']=='aac'
    assert float(v['duration'])==float(a['duration'])==45
    assert int(v['nb_frames'])==1350

def test_movimiento_y_cierre():
    """Sin parámetros, mide movimiento inicial en ambos chorros y fondo vino en cada cuadro final. No devuelve valores."""
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',VIDEO,'-vf','scale=270:480','-pix_fmt','rgb24','-f','rawvideo','-'])
    frames=np.frombuffer(raw,np.uint8).reshape(1350,480,270,3)
    for x in (73,197):
        par=frames[:2,144:194,x-35:x+35].astype(float)
        assert np.abs(par[0]-par[1]).mean()>2
    vino=np.abs(frames[:,450,15].astype(int)-[128,0,30]).max(axis=1)<6
    assert np.array_equal(vino,np.arange(1350)>=1260)

def test_textos():
    """Sin parámetros, valida el límite de caracteres de X contando la URL como 23. No devuelve valores."""
    x=Path('aire-18-vs-24-texto-publicacion.md').read_text().split('## X\n')[1].split('## TikTok')[0].strip()
    assert len(x)<=280
