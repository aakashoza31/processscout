import math

import sand3d as s3d


def elbow_pipe_fitting_alone():
    b0 = elbow_pipe_fitting_body()
    return s3d.assembly("elbow_pipe_fitting_alone", b0)


def elbow_pipe_fitting_body():
    return s3d.group(
        "elbow_pipe_fitting_body",
        s3d.transform(
            elbow_pipe_fitting("elbow_pipe_fitting"), x=0, y=0, z=101.12, rx=0, ry=0, rz=0
        ),
    )


def elbow_pipe_fitting(
    name,
    d=106,
    bore=70.31,
    socket_d=84.93,
    radius=53.53,
    length=73,
    socket_depth=34,
    edge=1.81,
    bevel=1.475,
    base_x=-22.65,
    base_z=-101.125,
):
    tangent_z = base_z + length
    center_x = base_x + radius
    q = math.sqrt(0.5)
    end_x = center_x - radius * q
    end_z = tangent_z + radius * q
    lower = s3d.at(s3d.extrude(name, s3d.circle(d), length + edge), x=base_x, z=base_z)
    upper = s3d.at(
        s3d.extrude("upper", s3d.circle(d), length + edge),
        x=end_x - edge * q,
        z=end_z - edge * q,
        ry=45,
    )
    bend = curved_solid("bend", d, radius, center_x, tangent_z)
    body = s3d.join(lower, upper, bend)
    passage = curved_solid("curved passage", bore, radius, center_x, tangent_z)
    body = s3d.cut(body, passage)
    bottom = s3d.Frame((base_x, 0, base_z), (0, 0, -1))
    top = s3d.Frame((end_x + length * q, 0, end_z + length * q), (q, 0, q))
    body = socket_bore(body, bottom, bore, socket_d, length + edge, socket_depth, bevel)
    body = socket_bore(body, top, bore, socket_d, length + edge, socket_depth, bevel)
    return body


def curved_solid(name, d, radius, x, z):
    path = s3d.arc(center=(x, z), r=radius, start=135, end=180)
    return s3d.at(s3d.wire(name, path, d), rx=90)


def socket_bore(body, frame, bore, socket_d, length, depth, bevel):
    return s3d.hole(
        body, bore, on=frame, depth=length, cbore=(socket_d, depth), csk=(socket_d + 2 * bevel, 90)
    )
