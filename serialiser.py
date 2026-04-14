class BookDynamicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        fields = kwargs.pop('fields', None)
        super().__init__(*args, **kwargs)

        if fields:
            allowed = set(fields)
            for field in list(self.fields):
                if field not in allowed:
                    self.fields.pop(field)
