# -*- codfing: utf-8 -*-
from odoo import models, fields 


class TodoTask (models.Model):
    _name = 'todo.task'
    _descrption = 'To-do Task'
    
    name = fields.Char('Descriptions', requiered=True)
    is_done = fields.Boolean('Done?')
    active = fields.Boolean('Active?', default=True)
    
