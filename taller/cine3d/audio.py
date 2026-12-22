# audio.py N : (en la carpeta de la voz) usa la mezcla de guerra/audio3.py con ambiente de cine -> mix3d.wav
import sys,os,re
A=os.path.dirname(os.path.abspath(__file__));N=sys.argv[1];s=open(A+'/../guerra/audio3.py').read().replace("'mix.wav'","'mix3d.wav'").replace('-i mix.wav','-i mix3d.wav');s=s.replace('open(sys.argv[1])',f"open('{A}/son{N}.py')");exec(re.search(r'^CORTES=.*$',open(f'{A}/escenas{N}.py').read(),re.M).group(0));exec(s)
