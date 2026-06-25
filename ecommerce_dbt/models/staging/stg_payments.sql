with source as (
    select * from {{ source('raw', 'OLIST_ORDER_PAYMENTS_DATASET') }}
),

renamed as (
    select
        ORDER_ID,
        PAYMENT_TYPE,
        PAYMENT_INSTALLMENTS,
        PAYMENT_VALUE
    from source
)

select * from renamed