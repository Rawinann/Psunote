from wtforms_sqlalchemy.orm import model_form
from flask_wtf import FlaskForm
from wtforms import Field, widgets, StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired

import models


class TagListField(Field):
    """
    Custom field for handling a comma-separated list of tags.
    """
    widget = widgets.TextInput()

    def __init__(self, label="", validators=None, remove_duplicates=True, **kwargs):
        super().__init__(label, validators, **kwargs)
        self.remove_duplicates = remove_duplicates
        self.data = []

    def process_formdata(self, valuelist):
        """Processes data from form submission (POST)."""
        if valuelist:
            data = [x.strip() for x in valuelist[0].split(",") if x.strip()]
            if self.remove_duplicates:
                self.data = list(set(data))
            else:
                self.data = data
        else:
            self.data = []

    def _value(self):
        """Processes data for rendering the form (GET)."""
        if not self.data:
            return ""
        
        # This part handles the list of Tag objects from SQLAlchemy
        # It checks the type of the first item to decide how to format the output
        if self.data and hasattr(self.data[0], 'name'):
            return ", ".join(tag.name for tag in self.data)
        
        # This part handles a simple list of strings, e.g. from form submission
        return ", ".join(self.data)


BaseNoteForm = model_form(
    models.Note, base_class=FlaskForm, exclude=["created_date", "updated_date"], db_session=models.db.session
)


class NoteForm(BaseNoteForm):
    """
    Form for creating and editing notes.
    """
    tags = TagListField("Tags (comma separated)")


# เพิ่มคลาส TagForm นี้เข้าไป
class TagForm(FlaskForm):
    """
    Form for editing a tag name.
    """
    name = StringField("Tag Name", validators=[DataRequired()])