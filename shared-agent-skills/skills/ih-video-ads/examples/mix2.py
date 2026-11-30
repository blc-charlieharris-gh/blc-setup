# House-style mix: voice levelled, music ducked under every spoken line (sidechain), back up in the gaps
import json, subprocess, sys
import build
for ad in sys.argv[1:]:
    P = build.PLANS[ad]; plan = json.load(open(f'build/{ad}.json')); dur = plan['dur']
    fc = (f"[0:a]loudnorm=I=-23:TP=-3:LRA=9,aresample=44100,aformat=channel_layouts=stereo,volume=0.8,apad=whole_dur={dur:.2f},asplit=2[v][sc];"
          f"[1:a]atrim=start=0,asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=stereo,loudnorm=I=-29:TP=-5,afade=t=in:d=0.4,afade=t=out:st={dur-0.5:.2f}:d=0.5[m0];"
          f"[m0][sc]sidechaincompress=threshold=0.008:ratio=20:attack=15:release=400:makeup=1[md0];[md0]volume='if(lt(t,{dur-2.9:.2f}),1,1+min(1,(t-{dur-2.9:.2f})/0.6))':eval=frame[md];"
          f"[v][md]amix=inputs=2:normalize=0:duration=longest,apad=whole_dur={dur:.2f},atrim=0:{dur:.2f},loudnorm=I=-15:TP=-1.5:LRA=11[out]")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'build/{ad}_vo.wav', '-stream_loop', '-1', '-i', f"music/{P['music']}.mp3", '-filter_complex', fc, '-map', '[out]', '-ar', '48000', f'build/{ad}_mix.wav'], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'parts/{ad}_a.mp4', '-i', f'parts/{ad}_b.mp4', '-i', f'build/{ad}_mix.wav', '-filter_complex', '[0:v][1:v]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', f'out/{ad}.mp4'], check=True)
    print(ad, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'out/{ad}.mp4'], capture_output=True, text=True).stdout.strip())
