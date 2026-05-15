$( document ).ready(function() {
    $('.grid .grid-item').on('click', function(e) {
        var $clicked = $(this);
        $clicked.parent('.grid').find('.grid-item').not($clicked).removeClass('active');  
        $clicked.parent('.grid').find('.grid-details').not($clicked).addClass('hidden');  
        $clicked.parent('.grid').find('.grid-title').not($clicked).removeClass('hidden');  
        $clicked.addClass('active');
        $('.grid .grid-item.active .grid-title').addClass('hidden');   
        $('.grid .grid-item.active .grid-details').removeClass('hidden');
        e.stopPropagation();
    });
    $('.fa.fa-close').click(function(e) {
        e.stopPropagation();
        var $clicked = $(this);
        $clicked.parents('.grid-item').find('.grid-title').removeClass('hidden');  
        $clicked.parents('.grid-details').addClass('hidden');              
        $clicked.parents('.grid-item').removeClass('active');
    });   
    $('i.fa.fa-heart-o').click(function(e) {
        e.stopPropagation();
        console.log('Liked recipe');
        var $clicked = $(this);
        $clicked.toggleClass('fa-heart-o');
        $clicked.toggleClass('fa-heart');
        $clicked.parents('.grid-item').toggleClass('liked');
    });
});

