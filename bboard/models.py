from django.db import models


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

    # KINDS = (
    #     ('Buy-sell', (
    #         ('b', 'Buy'),
    #         ('s', 'Sell'),
    #     )),
    #     ('exchange', (
    #         ('c', 'Exchange'),
    #     )),
    # )

    KINDS = (
        (None, 'Choose the action'),
        ('b', 'Buy'),
        ('s', 'Sell'),
        ('c', 'Exchange'),
    )

    kind = models.CharField(
        max_length=1,
        choices=KINDS,
        default='s',
        verbose_name='type of advert',
    )


    title = models.CharField(
        max_length=50,
        verbose_name='Product',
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
        verbose_name='Price'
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

    class Meta:
        verbose_name = 'advert'
        ordering = ['-published']






