import vapoursynth as vs

core = vs.core

clip = core.std.BlankClip(width=640, height=360, format=vs.YUV420P8, length=120, fpsnum=24, fpsden=1)
clip = core.text.Text(clip, text="Hello VapourSynth!", alignment=5, scale=2)

clip.set_output()