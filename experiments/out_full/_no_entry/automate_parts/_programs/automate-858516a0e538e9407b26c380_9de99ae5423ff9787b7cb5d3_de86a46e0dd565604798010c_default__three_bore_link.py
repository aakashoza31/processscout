import math

import sand3d as s3d


def three_bore_link_alone():
    b0 = three_bore_link_body()
    return s3d.assembly("three_bore_link_alone", b0)


def three_bore_link_body():
    return s3d.group(
        "three_bore_link_body",
        s3d.transform(three_bore_link("three_bore_link"), x=0, y=0, z=15, rx=0, ry=0, rz=0),
    )


def three_bore_link(name, w=30, length=100, h=30, bore_d=20, pitch=37.7):
    thickness = h / 3
    transition = length / 2
    pad_length = (length - transition) / 2
    mid_scale = math.sqrt(0.5)
    strap = s3d.loft(
        name,
        s3d.rect(w, thickness),
        s3d.at(s3d.rect(w * mid_scale, thickness * mid_scale), z=transition / 2, rz=-45),
        s3d.at(s3d.rect(w, thickness), z=transition, rz=-90),
    )
    strap = s3d.at(strap, rx=90, y=transition / 2)
    end = s3d.extrude("flat_end", s3d.rect(w, pad_length), thickness, both=True)
    end = s3d.at(end, y=(length + transition) / 4)
    upright = s3d.extrude("upright_end", s3d.rect(thickness, pad_length), h, both=True)
    upright = s3d.at(upright, y=-(length + transition) / 4)
    strap = s3d.join(strap, end, upright)
    return radial_bores(strap, bore_d, pitch)


def radial_bores(ob, diameter, pitch):
    s3d.hole(ob, diameter, on=s3d.Frame((0, pitch, 0)))
    s3d.hole(ob, diameter, on=s3d.Frame((0, -pitch, 0), normal=(1, 0, 0)))
    s3d.hole(ob, diameter, on=s3d.Frame().turn(ry=45))
    return ob
