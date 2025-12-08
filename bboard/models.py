from wsgiref.validate import validator
from django.core import validators
from django.core.exceptions import ValidationError
from django.db import models


def validate_even(val):
    if val % 2!=0:
        raise ValidationError('%(value)s is odd', code='odd', params={'value': val})

class Rubric(models.Model):
    name = models.CharField(
        max_length=20,
        db_index=True,
        verbose_name='name'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Rubric'
        verbose_name_plural = 'Rubrics'
        ordering = ('name',)


# Create your models here.

class Bb(models.Model):  # название базы данных или "модель"
    # KINDS = (
    #     ('b', 'Buy'),
    #     ('s', 'Sell'),
    #     ('c', 'Exchange'),
    # )

    KINDS = (
        ('Buy-sell', (
            ('b', 'Buy'),
            ('s', 'Sell'),
        )),
        ('exchange', (
            ('c', 'Exchange'),
        )),
    )

    # KINDS = (
    #     (None, 'Choose the action'),
    #     ('b', 'Buy'),
    #     ('s', 'Sell'),
    #     ('c', 'Exchange'),
    # )

    kind = models.CharField(
        max_length=1,
        choices=KINDS,
        default='s',
        verbose_name='type of advert',
    )


    title = models.CharField(
        max_length=50,
        verbose_name='Product',
        validators=[
            validators.RegexValidator(regex='^.{4,}$'),
        ],
        error_messages={'invalid': 'enter at least 4 simbols, bro<3'}
    )
    content = models.TextField(
        null=True,
        blank=True,
        verbose_name='About'
    )
    price = models.DecimalField(
        max_digits=13,   #обязательно
        decimal_places=2,  #обязательно
        null=True,
        blank=True,
        verbose_name='Price',
        validators = [validate_even],
    )
    published = models.DateTimeField(
        auto_now_add=True,
        db_index = True,
        verbose_name='Published'
    )

    # it will connect with Bb db
    rubric = models.ForeignKey(
        'Rubric',
        null=True,
        on_delete=models.PROTECT, # definitely
        verbose_name='Rubric',
    )



    def __str__(self):
        return f'Advert: {self.title}'

    # def save(self, *args, **kwargs):
    #     super().save(*args, **kwargs)

    # def delete(self, *args, **kwargs):
    #     if self.need_to_delete:
    #         super().delete(*args, **kwargs)

    def title_and_price(self):
        if self.price:
            return f'{self.title}({self.price})'
        else:
            return self.title


    title_and_price.short_description = 'title and price'

    def clean(self):
        errors = {}

        if not self.content:
            errors['content'] = ValidationError('type description for the product')

        if self.price and self.price<0:
            errors['price'] = ValidationError('type positive number')

        if errors:
            raise ValidationError(errors)

    class Meta:
        verbose_name = 'advert'
        ordering = ['-published']





