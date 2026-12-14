import math

import sand3d as s3d


def perforated_connector_alone():
    b0 = perforated_connector_body()
    return s3d.assembly("perforated_connector_alone", b0)


def perforated_connector_body():
    return s3d.group(
        "perforated_connector_body",
        s3d.transform(
            perforated_connector("perforated_connector"), x=0, y=0, z=8, rx=0, ry=0, rz=0
        ),
    )


def perforated_connector(
    name, w=32, d=11.2, h=16, stud_d=5, stud_length=1.2, bore_d=5.1, bore_depth=9, row_pitch=9
):
    body = s3d.at(s3d.extrude(name, s3d.rect(w, d - stud_length), h, both=True), y=stud_length / 2)
    add_studs(body, stud_d, stud_length, w / 4, row_pitch)
    drill_bores(body, bore_d, bore_depth, w / 4, row_pitch)
    return body


def add_studs(body, diameter, length, pitch, row_pitch):
    frames = s3d.grid(4, 2, pitch, row_pitch, on=s3d.bbox(body, "-Y"))
    studs = s3d.at(s3d.cylinder("stud", diameter, length), on=frames)
    s3d.join(body, studs)


def drill_bores(body, diameter, depth, pitch, row_pitch):
    frames = s3d.grid(4, 2, pitch, row_pitch, on=s3d.bbox(body, "+Y"))
    s3d.hole(body, diameter, depth=depth, on=frames)
