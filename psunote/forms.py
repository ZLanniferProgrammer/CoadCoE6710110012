from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, Field, widgets
from wtforms.validators import DataRequired


class TagListField(Field):
    widget = widgets.TextInput()

    def __init__(self, label="", validators=None, remove_duplicates=True, **kwargs):
        super().__init__(label, validators, **kwargs)
        self.remove_duplicates = remove_duplicates

    def process_data(self, value):
        if value is None:
            self.data = []
        elif isinstance(value, list):
            self.data = value
        else:
            self.data = [str(value)]

    def process_formdata(self, valuelist):
        if valuelist:
            data = [x.strip() for x in valuelist[0].split(",") if x.strip()]
        else:
            data = []

        if self.remove_duplicates:
            result = []
            for item in data:
                if item not in result:
                    result.append(item)
            self.data = result
        else:
            self.data = data

    def _value(self):
        if not self.data:
            return ""
        return ", ".join(str(x) for x in self.data)


class NoteForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired()])
    description = TextAreaField("Description")
    tags = TagListField("Tags")