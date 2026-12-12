#!/bin/bash
# $1 dir, $2 scene list, $3 output name
cd "$1" && printf "file '%s'\n" $2 > list.txt && ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video_only.mp4 && \
ffmpeg -y -loglevel error -i voice.wav -i pad.wav -filter_complex "[0:a]aresample=48000,highpass=f=70,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=120,aformat=channel_layouts=stereo,asplit=2[vo1][vo2];[1:a]volume=0.07,aformat=channel_layouts=stereo[mu];[mu][vo1]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[md];[vo2][md]amix=inputs=2:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[out]" -map "[out]" -ar 48000 mix.wav && \
ffmpeg -y -loglevel error -i video_only.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart final.tmp.mp4 && mv final.tmp.mp4 "$3" && ffprobe -v error -show_entries format=duration -of csv=p=0 "$3"
