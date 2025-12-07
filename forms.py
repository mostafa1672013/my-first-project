from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, EqualTo, ValidationError

# دالة التحقق من رقم الهاتف (11 رقمًا)
def validate_phone_length(form, field):
    if len(field.data) != 11 or not field.data.isdigit():
        raise ValidationError('يجب أن يتكون رقم الهاتف من 11 رقمًا فقط.')

class ClientForm(FlaskForm):
    # 💥 تم تعديل رسالة DataRequired 💥
    client_name = StringField('اسم العميل:', 
                              validators=[DataRequired(message='الرجاء استيفاء حقل اسم العميل.')]) 
                              
    # 💥 تم تعديل رسالة DataRequired 💥
    phone_number = StringField('رقم الهاتف:', 
                               validators=[DataRequired(message='الرجاء استيفاء حقل رقم الهاتف.'), 
                                           validate_phone_length])
                                           
    # 💥 تم تعديل رسالة DataRequired 💥
    phone_confirm = StringField('تأكيد رقم الهاتف:', 
                                validators=[DataRequired(message='الرجاء استيفاء حقل تأكيد الهاتف.'), 
                                            EqualTo('phone_number', message='رقما الهاتف غير متطابقين.'), 
                                            validate_phone_length])
                                            
    notes = TextAreaField('ملاحظات:')
    submit = SubmitField('ترحيل البيانات')