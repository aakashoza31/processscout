import math

import sand3d as s3d


def inclined_support_alone():
    b0 = inclined_support_body()
    return s3d.assembly("inclined_support_alone", b0)


def inclined_support_body():
    return s3d.group(
        "inclined_support_body",
        s3d.transform(inclined_support("inclined_support"), x=0, y=0, z=33.17, rx=0, ry=0, rz=0),
    )


def inclined_support(name, width=67.1, depth=25.4, height=66.35, bore_d=7.62, pitch=12.7):
    profile = s3d.poly([(-width / 2, -height / 2), (width / 2, -height / 2), (-0.82, height / 2)])
    body = s3d.at(s3d.extrude(name, profile, depth, both=True), rx=90)
    bore_row(body, 5, pitch * 0.9, -0.3, -26.3, bore_d, depth / 2)
    bore_row(body, 4, pitch, -0.9, -15.75, bore_d, depth / 2)
    bore_row(body, 3, pitch, -1.08, -6.1, bore_d, depth / 2)
    bore_row(body, 2, pitch, -1.08, 5.05, bore_d, depth / 2)
    bore_row(body, 1, pitch, -1.08, 17.95, bore_d, depth / 2)
    return body


def bore_row(body, count, pitch, x, z, diameter, length):
    frame = s3d.Frame((x, -length, z), normal=(0, -1, 0), up=(0, 0, 1))
    return s3d.hole(body, diameter, depth=length, on=s3d.grid(count, 1, pitch, on=frame))
