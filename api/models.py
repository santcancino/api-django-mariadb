# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class RevArticuloComprado(models.Model):
    artcom_id = models.AutoField(primary_key=True, db_comment='Id')
    artcom_nombre = models.CharField(max_length=255, db_comment='Nombre')
    artcom_fkcompra = models.ForeignKey('RevCompra', models.DO_NOTHING, db_column='artcom_fkcompra', db_comment='Compra')
    artcom_fkproducto = models.ForeignKey('RevProducto', models.DO_NOTHING, db_column='artcom_fkproducto', db_comment='Producto')
    artcom_cantidad = models.IntegerField(db_comment='Cantidad')
    artcom_preciounitario = models.DecimalField(db_column='artcom_precioUnitario', max_digits=12, decimal_places=2, db_comment='PrecioUnitario')  # Field name made lowercase.
    artcom_subtotal = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Subtotal')
    artcom_fechacaducidad = models.DateField(db_column='artcom_fechaCaducidad', db_comment='FechaCaducidad')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'rev_articulo_comprado'


class RevArticuloDespensa(models.Model):
    artdes_id = models.AutoField(primary_key=True, db_comment='Id')
    artdes_fkdespensa = models.ForeignKey('RevDespensa', models.DO_NOTHING, db_column='artdes_fkdespensa', db_comment='Despensa')
    artdes_fkproducto = models.ForeignKey('RevProducto', models.DO_NOTHING, db_column='artdes_fkproducto', db_comment='Producto')
    artdes_existencia = models.IntegerField(db_comment='Existencia')

    class Meta:
        managed = False
        db_table = 'rev_articulo_despensa'


class RevArticuloLista(models.Model):
    artlis_id = models.AutoField(primary_key=True, db_comment='Id')
    artlis_nombre = models.CharField(max_length=255, db_comment='Nombre')
    artlis_fklistacompra = models.ForeignKey('RevListaCompra', models.DO_NOTHING, db_column='artlis_fklistaCompra', db_comment='ListaCompra')  # Field name made lowercase.
    artlis_fkproducto = models.ForeignKey('RevProducto', models.DO_NOTHING, db_column='artlis_fkproducto', db_comment='Producto')
    artlis_cantidadnecesaria = models.IntegerField(db_column='artlis_cantidadNecesaria', db_comment='CantidadNecesaria')  # Field name made lowercase.
    artlis_costoestimado = models.DecimalField(db_column='artlis_costoEstimado', max_digits=12, decimal_places=2, db_comment='CostoEstimado')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'rev_articulo_lista'


class RevCategoria(models.Model):
    cat_id = models.AutoField(primary_key=True, db_comment='Id')
    cat_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'rev_categoria'


class RevCompra(models.Model):
    com_id = models.AutoField(primary_key=True, db_comment='Id')
    com_nombre = models.CharField(max_length=255, db_comment='Nombre')
    com_fecha = models.DateField(db_comment='Fecha')
    com_comprador = models.CharField(max_length=255, db_comment='Comprador')
    com_fktienda = models.ForeignKey('RevTienda', models.DO_NOTHING, db_column='com_fktienda', db_comment='Tienda')
    com_total = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Total')

    class Meta:
        managed = False
        db_table = 'rev_compra'


class RevDespensa(models.Model):
    des_id = models.AutoField(primary_key=True, db_comment='Id')
    des_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'rev_despensa'


class RevListaCompra(models.Model):
    liscom_id = models.AutoField(primary_key=True, db_comment='Id')
    liscom_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'rev_lista_compra'


class RevMarca(models.Model):
    mar_id = models.AutoField(primary_key=True, db_comment='Id')
    mar_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'rev_marca'


class RevMovimiento(models.Model):
    mov_id = models.AutoField(primary_key=True, db_comment='Id')
    mov_fkproducto = models.ForeignKey('RevProducto', models.DO_NOTHING, db_column='mov_fkproducto', db_comment='Producto')
    mov_fecha = models.DateField(db_comment='Fecha')
    mov_cantidad = models.IntegerField(db_comment='Cantidad')
    mov_fktipomovimiento = models.ForeignKey('RevTipoMovimiento', models.DO_NOTHING, db_column='mov_fktipoMovimiento', db_comment='TipoMovimiento')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'rev_movimiento'


class RevProducto(models.Model):
    pro_id = models.AutoField(primary_key=True, db_comment='Id')
    pro_nombre = models.CharField(max_length=255, db_comment='Nombre')
    pro_fkcategoria = models.ForeignKey(RevCategoria, models.DO_NOTHING, db_column='pro_fkcategoria', db_comment='Categoria')
    pro_fkunidadmedida = models.ForeignKey('RevUnidadMedida', models.DO_NOTHING, db_column='pro_fkunidadMedida', db_comment='UnidadMedida')  # Field name made lowercase.
    pro_fkmarca = models.ForeignKey(RevMarca, models.DO_NOTHING, db_column='pro_fkmarca', db_comment='Marca')
    pro_refrigerado = models.IntegerField(db_comment='Refrigerado')
    pro_precioestimado = models.DecimalField(db_column='pro_precioEstimado', max_digits=12, decimal_places=2, db_comment='PrecioEstimado')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'rev_producto'


class RevTienda(models.Model):
    tie_id = models.AutoField(primary_key=True, db_comment='Id')
    tie_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'rev_tienda'


class RevTipoMovimiento(models.Model):
    tipmov_id = models.AutoField(primary_key=True, db_comment='Id')
    tipmov_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'rev_tipo_movimiento'


class RevUnidadMedida(models.Model):
    unimed_id = models.AutoField(primary_key=True, db_comment='Id')
    unimed_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'rev_unidad_medida'
