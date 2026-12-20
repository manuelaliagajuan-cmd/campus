<?php
define('CEC_404_TEST', true);
require __DIR__.'/../404.php';
$cases = [
    ['/idiomass/','/idiomas/'], ['/en/inglss/','/en/ingles/'],
    ['/refuerzo-escolar/','/refuerzo-academico/'], ['/español/','/idiomas/'],
    ['/fr/sobre-nosotors/','/fr/sobre-nosotros/'], ['/preinscripciones/','/inscripciones/'],
    ['/preinscripciones/en/','/inscripciones/en/'], ['/ar/alquiler-aulas/','/ar/alquiler-de-aulas/'],
    ['/idiomas/',null], ['/inscripciones/en/',null], ['/en/ingles/',null],
    ['/cec-pagina-inexistente-404/',null], ['/api/idiomass/',null], ['/idiomass.js',null],
    ['/cec-assets/error.css',null], ['//idiomass/',null], ['/en%2fidiomass/',null], ['/404.php',null]
];
foreach ($cases as [$uri,$expected]) {
    [,,$actual] = cec_resolve($uri);
    if ($expected !== $actual) { fwrite(STDERR,"Unexpected result: $uri → ".var_export($actual,true)."\n"); exit(1); }
}
echo "404 route tests passed\n";
