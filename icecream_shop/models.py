from django.db import models



class Person(models.Model):
    name = models.CharField(
        max_length=20,
        verbose_name='first name',
        db_index=True,
    )
    l_name = models.CharField(
        max_length=20,
        verbose_name='last name',
        db_index=True,
    )

    phone = models.CharField(
        max_length=15,
        verbose_name='phone_number',
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Person'
        ordering = ('name', )




class Child(models.Model):
    name = models.CharField(
        max_length=20,
        verbose_name='first name',
    )

    l_name = models.CharField(
        max_length=20,
        verbose_name='last name',
    )

    age = models.CharField(
        max_length=18,
        verbose_name='age',
    )

    parent = models.ForeignKey(
        'Person',
        on_delete=models.PROTECT,
        verbose_name='Parent',
        related_name='children',
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Child'
        ordering = ('name', )




class Shop(models.Model):
    name = models.CharField(
        max_length=20,
        verbose_name='name of shop',
    )
    address = models.CharField(
        max_length=20,
        verbose_name='address',
        null=False,
    )
    icecream = models.ManyToManyField(
        'Icecream',
            related_name='shops',
            verbose_name='Icecreams in shop'
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Shop'
        ordering = ('name',)




class Icecream(models.Model):
    STATUS_CHOICES = [
        ('in', 'В наличии'),
        ('out', 'Нет в наличии'),
    ]

    status = models.CharField(
        max_length=3,
        choices=STATUS_CHOICES,
        default='in'
    )

    taste = models.CharField(
        max_length=15,
        null=False,
    )

    def __str__(self):
        return self.taste

    class Meta:
        verbose_name = 'Icecream'
        ordering = ('taste',)
