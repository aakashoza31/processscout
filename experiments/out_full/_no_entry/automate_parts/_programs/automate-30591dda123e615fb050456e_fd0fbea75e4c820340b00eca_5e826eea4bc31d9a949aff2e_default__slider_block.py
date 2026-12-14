import math

import sand3d as s3d


def slider_block_alone():
    b0 = slider_block_body()
    return s3d.assembly("slider_block_alone", b0)


def slider_block_body():
    return s3d.group(
        "slider_block_body",
        s3d.transform(slider_block("slider_block"), x=0, y=0, z=40, rx=0, ry=0, rz=0),
    )


def slider_block(name, w=35, d=10, h=80, bore_d=8.5, bore_pitch=44.5):
    clip = (w - 24) / 2
    outline = s3d.poly(
        [
            (-w / 2 + clip, -h / 2),
            (w / 2 - clip, -h / 2),
            (w / 2, -h / 2 + clip),
            (w / 2, h / 2 - clip),
            (w / 2 - clip, h / 2),
            (-w / 2 + clip, h / 2),
            (-w / 2, h / 2 - clip),
            (-w / 2, -h / 2 + clip),
        ]
    )
    block = s3d.at(s3d.extrude(name, outline, d, both=True), rx=90)
    drill_pattern(block, bore_d, bore_pitch)
    return block


def drill_pattern(block, bore_d, bore_pitch):
    frames = s3d.grid(1, 2, 0, bore_pitch, on=block.face("+Y"))
    s3d.hole(block, bore_d, on=frames)
