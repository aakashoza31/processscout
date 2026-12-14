import math
import sand3d as s3d


def perforated_linkage_set():
    connector_set = connector_set_body()
    sliding_connector = connector(connector_set, "sliding_connector", x=20.88, y=15.29, z=103.42, rx=-90)
    return s3d.assembly("perforated_linkage_set", connector_set, sliding_connector)


def connector(parent, name, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    frame = s3d.local(parent, x, y, z, rx, ry, rz)
    sliding_connector = s3d.at(sliding_connector_body(f"{name}"), on=frame)
    s3d.joint(f"{name}_slide", sliding_connector, frame, kind="prismatic", range=(-50, 30.6))
    s3d.joint(f"{name}_spin", sliding_connector, frame, kind="continuous")
    return sliding_connector


def connector_set_body():
    perforated_connector_1 = s3d.transform(
        perforated_connector("perforated_connector_1"), x=32.88, y=19.69, z=98.92, rx=0, ry=0, rz=0
    )
    perforated_connector_2 = s3d.transform(
        perforated_connector("perforated_connector_2"), x=128.88, y=19.69, z=98.92, rx=0, ry=0, rz=0
    )
    perforated_connector_4 = s3d.transform(
        perforated_connector("perforated_connector_4"), x=-82.77, y=37.55, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_5 = s3d.transform(
        perforated_connector("perforated_connector_5"), x=-53.52, y=-2.9, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_6 = s3d.transform(
        perforated_connector("perforated_connector_6"), x=-3.55, y=-40.17, z=11.96, rx=0, ry=0, rz=0
    )
    perforated_connector_7 = s3d.transform(
        perforated_connector("perforated_connector_7"), x=-45.3, y=-40.29, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_8 = s3d.transform(
        perforated_connector("perforated_connector_8"), x=-93.78, y=-2.31, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_9 = s3d.transform(
        perforated_connector("perforated_connector_9"), x=-31.36, y=-21.64, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_10 = s3d.transform(
        perforated_connector("perforated_connector_10"), x=0.88, y=19.69, z=98.92, rx=0, ry=0, rz=0
    )
    perforated_connector_11 = s3d.transform(
        perforated_connector("perforated_connector_11"), x=-110.83, y=20.77, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_12 = s3d.transform(
        perforated_connector("perforated_connector_12"), x=-70.31, y=17.23, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_13 = s3d.transform(
        perforated_connector("perforated_connector_13"), x=64.88, y=19.69, z=98.92, rx=0, ry=0, rz=0
    )
    perforated_connector_14 = s3d.transform(
        perforated_connector("perforated_connector_14"), x=14.03, y=-19.99, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_15 = s3d.transform(
        perforated_connector("perforated_connector_15"), x=-128.91, y=40.27, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_16 = s3d.transform(
        perforated_connector("perforated_connector_16"), x=-74.88, y=-22.13, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_17 = s3d.transform(
        perforated_connector("perforated_connector_17"), x=-9.95, y=-1.3, z=8, rx=0, ry=0, rz=0
    )
    perforated_connector_18 = s3d.transform(
        perforated_connector("perforated_connector_18"), x=96.88, y=19.69, z=98.92, rx=0, ry=0, rz=0
    )
    return s3d.group(
        "connector_set",
        perforated_connector_1,
        perforated_connector_2,
        perforated_connector_4,
        perforated_connector_5,
        perforated_connector_6,
        perforated_connector_7,
        perforated_connector_8,
        perforated_connector_9,
        perforated_connector_10,
        perforated_connector_11,
        perforated_connector_12,
        perforated_connector_13,
        perforated_connector_14,
        perforated_connector_15,
        perforated_connector_16,
        perforated_connector_17,
        perforated_connector_18,
    )


def sliding_connector_body(name):
    piece = s3d.transform(perforated_connector(f"{name}_piece"), x=-4, y=4.5, z=-5.6, rx=90, ry=0, rz=0)
    return s3d.group(name, piece)


def perforated_connector(name, w=32, d=11.2, h=16, stud_d=5, stud_length=1.2, bore_d=5.1, bore_depth=9, row_pitch=9):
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
