import math

import sand3d as s3d


def mounting_flange_alone():
    b0 = mounting_flange_body()
    return s3d.assembly("mounting_flange_alone", b0)


def mounting_flange_body():
    return s3d.group(
        "mounting_flange_body",
        s3d.transform(mounting_flange("mounting_flange"), x=0, y=0, z=268, rx=0, ry=0, rz=0),
    )


def mounting_flange(name, w=536, depth=130, bore_d=200, shaft_d=230, shaft_len=110):
    t = (depth - shaft_len) / 2
    clip = w * 0.12
    plate = s3d.at(
        s3d.extrude(name + " plate", s3d.rect(w, w, chamfer=clip), t, both=True),
        rx=90,
        y=depth / 2 - t / 2,
    )
    other = s3d.transform(s3d.copy(plate), mirror="y")
    sleeve = s3d.at(s3d.tube(name + " sleeve", shaft_d, bore_d, shaft_len), rx=90, y=shaft_len / 2)
    flange = s3d.join(plate, other, sleeve)
    plane = s3d.Frame(normal=(0, 1, 0))
    s3d.hole(flange, bore_d, on=plane)
    holes = s3d.ring(4, 274.63, start=45, on=plane)
    s3d.hole(flange, 20, on=holes.move(y=depth / 2 - t / 2))
    s3d.hole(flange, 20, on=holes.move(y=-(depth / 2 - t / 2)))
    return flange
