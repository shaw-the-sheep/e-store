from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, SubmitField, FloatField, IntegerField, BooleanField
from wtforms.validators import DataRequired, length, NumberRange
from flask_wtf.file import FileField


class SignUpForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()], render_kw={'placeholder': 'Email'})
    username = StringField('Username', validators=[DataRequired(), length(min=2)], render_kw={'placeholder': 'Username'})
    address = StringField('Address', validators=[DataRequired(), length(min=2)], render_kw={'placeholder': 'Address'})
    password1 = PasswordField('Enter Your Password', validators=[DataRequired(), length(min=6)], render_kw={'placeholder': 'Password'})
    password2 = PasswordField('Confirm Your Password', validators=[DataRequired(), length(min=6)], render_kw={'placeholder': 'Confirm Password'})
    submit = SubmitField('Sign Up')


class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()], render_kw={'placeholder': 'Username'})
    password = PasswordField('Enter Your Password', validators=[DataRequired()], render_kw={'placeholder': 'Password'})
    submit = SubmitField('Log in')


class PasswordChangeForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[DataRequired(), length(min=6)], render_kw={'placeholder': 'Current Password'})
    new_password = PasswordField('New Password', validators=[DataRequired(), length(min=6)], render_kw={'placeholder': 'New Password'})
    confirm_new_password = PasswordField('Confirm New Password', validators=[DataRequired(), length(min=6)], render_kw={'placeholder': 'Confirm New Password'})
    change_password = SubmitField('Update')


class ShopItemsForm(FlaskForm): 
    product_name = StringField('Name of Product', validators=[DataRequired()], render_kw={'placeholder': 'Name of Product'})
    current_price = FloatField('Current Price', validators=[DataRequired()], render_kw={'placeholder': 'Current Price'})
    previous_price = FloatField('Previous Price', validators=[DataRequired()], render_kw={'placeholder': 'Previous Price'})
    details = StringField('Details', validators=[DataRequired()], render_kw={'placeholder': 'Details'})
    in_stock = IntegerField('In Stock', validators=[DataRequired(), NumberRange(min=0)], render_kw={'placeholder': 'In Stock'})
    product_picture = FileField('Product Picture', validators=[DataRequired()], render_kw={'placeholder': 'Product Picture'})
    category = StringField('Category', validators=[DataRequired(), length(min=2)], render_kw={'placeholder': 'Category'})
    flash_sale = BooleanField('Flash Sale')
    add_product = SubmitField('Add Product')
    update_product = SubmitField('Update')