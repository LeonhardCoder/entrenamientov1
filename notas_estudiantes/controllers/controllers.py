# -*- coding: utf-8 -*-
# from odoo import http


# class NotasEstudiantes(http.Controller):
#     @http.route('/notas_estudiantes/notas_estudiantes', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/notas_estudiantes/notas_estudiantes/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('notas_estudiantes.listing', {
#             'root': '/notas_estudiantes/notas_estudiantes',
#             'objects': http.request.env['notas_estudiantes.notas_estudiantes'].search([]),
#         })

#     @http.route('/notas_estudiantes/notas_estudiantes/objects/<model("notas_estudiantes.notas_estudiantes"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('notas_estudiantes.object', {
#             'object': obj
#         })

